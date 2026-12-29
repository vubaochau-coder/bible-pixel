import 'dart:math';

/// Cách phóng một tranh pixel để phủ kín một vùng màn hình.
///
/// Hệ số luôn là số nguyên để mọi pixel to bằng nhau; phần dư bị cắt đều hai
/// bên. Mọi số đo là pixel vật lý của màn hình.
final class PixelScale {
  const PixelScale._(this.factor, this.left, this.top);

  factory PixelScale.cover({
    required int artWidth,
    required int artHeight,
    required int viewWidth,
    required int viewHeight,
  }) {
    final factor = max(
      1,
      max((viewWidth / artWidth).ceil(), (viewHeight / artHeight).ceil()),
    );
    return PixelScale._(
      factor,
      (viewWidth - artWidth * factor) ~/ 2,
      (viewHeight - artHeight * factor) ~/ 2,
    );
  }

  final int factor;

  /// Góc trên trái của tranh so với vùng hiển thị; nhỏ hơn hoặc bằng 0.
  final int left;
  final int top;
}
