import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:flutter/widgets.dart';

/// Dãy ô vuông chỉ trang đang đọc, luôn nằm trên một hàng.
///
/// Truyện dài thì cả dãy thu nhỏ cho vừa bề ngang, vì số trang không giới hạn.
class PageDots extends StatelessWidget {
  const PageDots({required this.index, required this.count, super.key});

  final int index;
  final int count;

  @override
  Widget build(BuildContext context) => FittedBox(
    fit: BoxFit.scaleDown,
    child: Row(
      mainAxisSize: MainAxisSize.min,
      spacing: 6,
      children: [
        for (var i = 0; i < count; i++)
          Container(
            width: 8,
            height: 8,
            color: i == index ? PixelColors.orange : const Color(0xFF7682A8),
          ),
      ],
    ),
  );
}
