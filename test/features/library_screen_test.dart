import 'package:biblepixel/app.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/strings.dart';
import 'package:flutter_test/flutter_test.dart';

import '../support/fake_bundle.dart';
import '../support/sample_content.dart';

void main() {
  Future<void> open(WidgetTester tester, FakeBundle bundle) async {
    await tester.pumpWidget(BiblePixelApp(repository: StoryRepository(bundle)));
    await tester.pumpAndSettle();
  }

  testWidgets('hiện truyện theo giao ước, ẩn mục trống', (tester) async {
    await open(tester, SampleContent().bundle());
    expect(find.text(Strings.oldTestament), findsOneWidget);
    expect(find.text('Bụi gai bốc cháy'), findsOneWidget);
    expect(find.text(Strings.newTestament), findsNothing);
  });

  testWidgets('chưa có truyện', (tester) async {
    final content = SampleContent()..catalog['stories'] = <Json>[];
    await open(tester, content.bundle());
    expect(find.text(Strings.noStories), findsOneWidget);
  });

  testWidgets('dữ liệu hỏng thì báo lỗi, không im lặng', (tester) async {
    await open(tester, FakeBundle({'assets/catalog.json': '{'}));
    expect(tester.takeException(), isNotNull);
    expect(find.text(Strings.loadFailed), findsOneWidget);
  });
}
