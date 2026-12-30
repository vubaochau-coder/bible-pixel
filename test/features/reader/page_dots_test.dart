import 'package:biblepixel/features/reader/page_dots.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  /// Vị trí từng ô khi dãy chỉ được rộng [width].
  Future<List<Rect>> dots(WidgetTester tester, int count, double width) async {
    await tester.pumpWidget(
      Directionality(
        textDirection: TextDirection.ltr,
        child: Center(
          child: SizedBox(
            width: width,
            child: PageDots(index: 0, count: count),
          ),
        ),
      ),
    );
    final found = find.byType(Container);
    return [for (var i = 0; i < count; i++) tester.getRect(found.at(i))];
  }

  testWidgets('truyện ngắn giữ cỡ ô 8 dp', (tester) async {
    final rects = await dots(tester, 10, 180);
    expect(rects.first.width, 8);
  });

  for (final count in [17, 40]) {
    testWidgets('$count trang vẫn nằm gọn một hàng', (tester) async {
      final rects = await dots(tester, count, 150);
      expect({for (final r in rects) r.top.round()}, hasLength(1));
      expect(rects.last.right - rects.first.left, lessThanOrEqualTo(150.01));
    });
  }
}
