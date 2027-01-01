import 'package:biblepixel/app.dart';
import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/features/reader/page_text_box.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/pixel/scene_view.dart';
import 'package:biblepixel/strings.dart';
import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

import '../support/fake_bundle.dart';
import '../support/memory_progress.dart';
import '../support/sample_content.dart';

/// Chờ ảnh giải mã xong. Không dùng `pumpAndSettle` vì cảnh cử động mãi.
Future<void> settle(WidgetTester tester) async {
  for (var i = 0; i < 10; i++) {
    await tester.runAsync(
      () => Future<void>.delayed(const Duration(milliseconds: 20)),
    );
    await tester.pump(const Duration(milliseconds: 100));
  }
}

void main() {
  late ProgressStore progress;
  setUp(() async {
    rootBundle.clear(); // bộ nhớ đệm của test trước làm test sau treo
    progress = await memoryProgress();
  });

  Future<void> openHome(WidgetTester tester, AssetBundle bundle) async {
    await tester.pumpWidget(BiblePixelApp(bundle: bundle, progress: progress));
    await settle(tester);
  }

  /// Mở app rồi vào danh sách của một phần, mặc định là Cựu Ước.
  Future<void> open(
    WidgetTester tester,
    AssetBundle bundle, [
    String testament = Strings.oldTestament,
  ]) async {
    await openHome(tester, bundle);
    await tester.tap(find.text(testament));
    await settle(tester);
  }

  Finder button(PixelIcon icon) =>
      find.byWidgetPredicate((w) => w is PixelButton && w.icon == icon);
  String? speaker(WidgetTester tester) =>
      tester.widget<SceneView>(find.byType(SceneView)).speaker;
  Finder avatar() => find.byType(RawImage);

  Future<void> tapButton(WidgetTester tester, PixelIcon icon) async {
    await tester.tap(button(icon));
    await tester.pump();
  }

  /// Mở truyện; danh sách dài thì cuộn tới trước.
  Future<void> openStory(
    WidgetTester tester, [
    String title = 'Bụi gai bốc cháy',
  ]) async {
    await tester.scrollUntilVisible(find.text(title), 200);
    await tester.pump();
    await tester.tap(find.text(title));
    await settle(tester);
  }

  group('trang chủ', () {
    testWidgets('hiện trước danh sách, nút quay lại về trang chủ', (
      tester,
    ) async {
      await openHome(tester, SampleContent().bundle());
      expect(find.text(Strings.appName), findsOne);
      expect(find.byType(SceneView), findsOne);
      expect(find.text('Bụi gai bốc cháy'), findsNothing);

      await tester.tap(find.text(Strings.oldTestament));
      await settle(tester);
      expect(find.text('Bụi gai bốc cháy'), findsOne);

      await tapButton(tester, PixelIcon.back);
      await settle(tester);
      expect(find.text(Strings.appName), findsOne);
      expect(find.text('Bụi gai bốc cháy'), findsNothing);
    });

    testWidgets('mỗi nút mở đúng phần của mình', (tester) async {
      final content = SampleContent();
      final old = (content.catalog['stories']! as List<Json>).single;
      content.catalog['stories'] = [
        old,
        {...old, 'id': 'nativity', 'title': 'Hang đá', 'testament': 'new'},
      ];
      await openHome(tester, content.bundle());
      await tester.tap(find.text(Strings.newTestament));
      await settle(tester);
      expect(find.text('Hang đá'), findsOne);
      expect(find.text('Bụi gai bốc cháy'), findsNothing);

      await tapButton(tester, PixelIcon.back);
      await settle(tester);
      await tester.tap(find.text(Strings.oldTestament));
      await settle(tester);
      expect(find.text('Bụi gai bốc cháy'), findsOne);
      expect(find.text('Hang đá'), findsNothing);
    });

    testWidgets('tranh hỏng vẫn vào được danh sách', (tester) async {
      final content = SampleContent()
        ..images.remove('assets/art/home/home.png');
      await openHome(tester, content.bundle());
      expect(tester.takeException(), isNotNull);
      expect(find.text(Strings.homeLoadFailed), findsOne);
      await tester.tap(find.text(Strings.oldTestament));
      await settle(tester);
      expect(find.text('Bụi gai bốc cháy'), findsOne);
    });

    testWidgets('không tràn trên màn hình nhỏ, chữ to', (tester) async {
      tester.view
        ..physicalSize = const Size(640, 1136)
        ..devicePixelRatio = 2;
      tester.platformDispatcher.textScaleFactorTestValue = 2;
      addTearDown(tester.view.reset);
      addTearDown(tester.platformDispatcher.clearAllTestValues);
      await openHome(tester, rootBundle); // tràn khung là test lỗi
      expect(find.text(Strings.oldTestament), findsOne);
    });
  });

  group('danh sách', () {
    testWidgets('hiện tên phần và các truyện', (tester) async {
      await open(tester, SampleContent().bundle());
      expect(find.text(Strings.oldTestament), findsOneWidget);
      expect(find.text('Bụi gai bốc cháy'), findsOneWidget);
      expect(find.text(Strings.newTestament), findsNothing);
      expect(find.text('Xuất Hành 3,1-12'), findsOneWidget);
      expect(find.text(Strings.finished), findsNothing);
      expect(find.textContaining('Trang'), findsNothing);
    });

    testWidgets('thẻ hiện trang đọc dở và đã đọc', (tester) async {
      await progress.markFinished('burning_bush');
      await progress.savePage('burning_bush', 2); // đang đọc lại
      await open(tester, SampleContent().bundle());
      expect(find.text(Strings.pageOf(3, 5)), findsOne);
      expect(find.text(Strings.finished), findsOne);
    });

    testWidgets('trang đã lưu vượt quá truyện thì hiện trang cuối', (
      tester,
    ) async {
      await progress.savePage('burning_bush', 8);
      await open(tester, SampleContent().bundle());
      expect(find.text(Strings.pageOf(5, 5)), findsOne);
    });

    testWidgets('chạm vào bìa cũng mở truyện', (tester) async {
      await open(tester, SampleContent().bundle());
      await tester.tap(find.byType(Image));
      await settle(tester);
      expect(find.byType(SceneView), findsOne);
    });

    testWidgets('không tràn trên màn hình nhỏ, chữ to', (tester) async {
      tester.view
        ..physicalSize = const Size(640, 1136)
        ..devicePixelRatio = 2;
      tester.platformDispatcher.textScaleFactorTestValue = 2;
      addTearDown(tester.view.reset);
      addTearDown(tester.platformDispatcher.clearAllTestValues);
      await progress.markFinished('burning_bush');
      await progress.savePage('burning_bush', 3);
      await open(tester, rootBundle); // tràn khung là test lỗi
      await tester.scrollUntilVisible(find.text(Strings.finished), 200);
      expect(find.text(Strings.finished), findsOne);
    });

    testWidgets('phần chưa có truyện vẫn quay về được', (tester) async {
      await openHome(tester, SampleContent().bundle());
      await tester.tap(find.text(Strings.newTestament));
      await settle(tester);
      expect(find.text(Strings.noStories), findsOneWidget);
      await tapButton(tester, PixelIcon.back);
      await settle(tester);
      expect(find.text(Strings.appName), findsOne);
    });

    testWidgets('dữ liệu hỏng thì báo lỗi, không im lặng', (tester) async {
      await open(tester, FakeBundle({'assets/catalog.json': '{'}));
      expect(tester.takeException(), isNotNull);
      expect(find.text(Strings.loadFailed), findsOneWidget);
    });
  });

  group('màn đọc', () {
    testWidgets('đọc từ đầu đến cuối, qua mọi loại chữ', (tester) async {
      await open(tester, SampleContent().bundle());
      await openStory(tester);

      // Lời kể.
      expect(find.text('Bỗng ông thấy một bụi gai đang cháy rực.'), findsOne);
      expect(avatar(), findsNothing);
      expect(speaker(tester), isNull);
      await tapButton(tester, PixelIcon.back); // trang đầu: không làm gì
      expect(find.bySemanticsLabel(Strings.pageOf(1, 5)), findsOne);

      // Hội thoại có tên và avatar.
      await tapButton(tester, PixelIcon.next);
      expect(find.text(keepNamesWhole('Mô-sê')), findsOne);
      expect(avatar(), findsOne);
      expect(speaker(tester), 'moses');

      // Lời Thiên Chúa không có avatar.
      await tapButton(tester, PixelIcon.next);
      expect(find.text(keepNamesWhole('Mô-sê! Mô-sê!')), findsOne);
      expect(find.text(Strings.divineSpeaker), findsOne);
      expect(speaker(tester), isNull);
      expect(avatar(), findsNothing);

      await tapButton(tester, PixelIcon.back);
      expect(find.text('Lạ quá!'), findsOne);

      for (var i = 0; i < 3; i++) {
        await tapButton(tester, PixelIcon.next);
      }
      expect(button(PixelIcon.next), findsNothing);
      await tapButton(tester, PixelIcon.done);
      await settle(tester);

      expect(find.text(Strings.oldTestament), findsOne);
      expect(find.bySemanticsLabel(RegExp(Strings.finished)), findsOne);
    });

    testWidgets('vuốt để sang trang, đóng rồi mở lại đúng chỗ', (tester) async {
      await open(tester, SampleContent().bundle());
      await openStory(tester);
      await tester.fling(find.byType(PixelPanel), const Offset(-200, 0), 800);
      await tester.pump();
      expect(find.text('Lạ quá!'), findsOne);

      await tapButton(tester, PixelIcon.close);
      await settle(tester);
      await openStory(tester);
      expect(find.text('Lạ quá!'), findsOne);
    });

    testWidgets('truyện hỏng thì báo lỗi', (tester) async {
      final content = SampleContent()..story.remove('title');
      await open(tester, content.bundle());
      await openStory(tester);
      expect(tester.takeException(), isNotNull);
      expect(find.text(Strings.storyLoadFailed), findsOne);
    });

    for (final (title, lastLine, testament) in [
      ('Bảy ngày sáng tạo', 'Trời đất đã hoàn thành.', Strings.oldTestament),
      ('A-đam và E-và', 'Ở phía đông khu vườn', Strings.oldTestament),
      ('Bụi gai bốc cháy', 'Ta sẽ ở với con.', Strings.oldTestament),
      ('Chúa Giáng Sinh', 'Những người chăn chiên ra về', Strings.newTestament),
      (
        'Ngôi Sao Dẫn Đường',
        'Vì thế, họ chọn một con đường khác',
        Strings.newTestament,
      ),
    ]) {
      testWidgets('"$title" đọc được trên màn hình nhỏ, chữ to', (
        tester,
      ) async {
        tester.view
          ..physicalSize = const Size(720, 1280)
          ..devicePixelRatio = 2;
        tester.platformDispatcher.textScaleFactorTestValue = 2;
        addTearDown(tester.view.reset);
        addTearDown(tester.platformDispatcher.clearAllTestValues);
        await open(tester, rootBundle, testament);
        await openStory(tester, title);
        while (button(PixelIcon.next).evaluate().isNotEmpty) {
          await tapButton(tester, PixelIcon.next); // tràn khung là test lỗi
        }
        expect(find.textContaining(lastLine), findsOne);
      });
    }
  });
}
