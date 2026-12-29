import 'package:biblepixel/features/reader/page_text_box.dart';
import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  testWidgets('tên có gạch nối không bị ngắt dòng ở mọi bề ngang', (_) async {
    const names = ['Khô-rếp', 'Áp-ra-ham', 'I-xa-ác', 'Gia-cóp'];
    final text = keepNamesWhole('Tổ tiên ông ở núi ${names.join(', ')}.');
    for (var width = 200.0; width <= 600; width += 7) {
      final painter = TextPainter(
        text: TextSpan(text: text, style: const TextStyle(fontSize: 20)),
        textDirection: TextDirection.ltr,
      )..layout(maxWidth: width);
      for (final name in names) {
        final start = text.indexOf(keepNamesWhole(name));
        final end = start + keepNamesWhole(name).length;
        final line = painter.getLineBoundary(TextPosition(offset: start));
        expect(line.end, greaterThanOrEqualTo(end), reason: '$name, $width');
      }
      painter.dispose();
    }
  });

  test('chỉ đổi gạch nối nằm giữa hai chữ', () {
    expect(keepNamesWhole('Xh 3,1-12 - hết'), 'Xh 3,1-12 - hết');
  });
}
