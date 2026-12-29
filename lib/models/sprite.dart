/// Một file ảnh gồm các khung hình cùng cỡ, xếp một hàng ngang.
final class SpriteSheet {
  const SpriteSheet({
    required this.image,
    required this.frameWidth,
    required this.frameHeight,
    required this.clips,
  });

  /// Đường dẫn từ `assets/art/`, vd "characters/moses.png".
  final String image;
  final int frameWidth;
  final int frameHeight;
  final Map<String, SpriteClip> clips;
}

/// Một cử động, lặp liền mạch.
final class SpriteClip {
  const SpriteClip(this.frames);

  /// Số thứ tự khung hình trong ảnh, bắt đầu từ 0.
  final List<int> frames;
}
