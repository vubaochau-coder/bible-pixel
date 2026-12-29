/// Phần hình của một trang.
sealed class Scene {
  const Scene();
}

/// Cảnh chibi: một nền tĩnh và các nhân vật, đồ vật cử động.
final class ChibiScene extends Scene {
  const ChibiScene({required this.background, required this.actors});

  static const int width = 90;
  static const int height = 120;

  /// Tên file (không đuôi) trong `assets/art/backgrounds/`.
  final String background;
  final List<Actor> actors;
}

/// Một tranh toàn cảnh, dùng cho cảnh trang nghiêm hoặc hùng vĩ.
final class PanoramaScene extends Scene {
  const PanoramaScene({required this.sprite, required this.clip});

  static const int width = 180;
  static const int height = 240;

  final String sprite;
  final String clip;
}

final class Actor {
  const Actor({
    required this.sprite,
    required this.clip,
    required this.x,
    required this.y,
    this.flip = false,
    this.character,
  });

  final String sprite;
  final String clip;

  /// Vị trí điểm neo (giữa cạnh dưới khung hình) trên lưới của [ChibiScene].
  final int x;
  final int y;

  /// Lật ngang.
  final bool flip;

  /// Id của nhân vật mà hình này thể hiện; `null` với con vật, đồ vật.
  final String? character;
}
