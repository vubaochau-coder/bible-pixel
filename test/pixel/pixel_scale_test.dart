import 'package:biblepixel/pixel/pixel_scale.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  for (final (width, factor) in [
    (720, 8),
    (1080, 12),
    (1220, 14),
    (1440, 16),
  ]) {
    test('bề ngang $width: phủ kín và không cắt vào vùng an toàn', () {
      final height = width * 4 ~/ 3;
      final scale = PixelScale.cover(
        artWidth: 90,
        artHeight: 120,
        viewWidth: width,
        viewHeight: height,
      );
      expect(scale.factor, factor);
      expect(scale.left, lessThanOrEqualTo(0));
      expect(scale.top, lessThanOrEqualTo(0));
      expect(scale.left + 90 * factor, greaterThanOrEqualTo(width));
      expect(scale.top + 120 * factor, greaterThanOrEqualTo(height));
      // Vùng an toàn chừa 6 pixel mỗi bên.
      expect(-scale.left / factor, lessThanOrEqualTo(6));
    });
  }

  test('màn hình ngắn thì chỉ cắt trên dưới', () {
    final scale = PixelScale.cover(
      artWidth: 90,
      artHeight: 120,
      viewWidth: 1080,
      viewHeight: 1152,
    );
    expect((scale.factor, scale.left, scale.top), (12, 0, -144));
  });
}
