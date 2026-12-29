import 'dart:ui' as ui;

import 'package:flutter/services.dart';

/// Giữ ảnh đã giải mã. Ai tạo thì người đó gọi [dispose].
final class SpriteCache {
  SpriteCache(this._bundle);

  final AssetBundle _bundle;
  final Map<String, ui.Image> _images = {};
  bool _disposed = false;

  /// [paths] tính từ `assets/art/`.
  Future<void> load(Iterable<String> paths) async {
    await Future.wait([
      for (final path in paths.toSet())
        if (!_images.containsKey(path)) _load(path),
    ]);
  }

  /// Ảnh phải được [load] trước.
  ui.Image operator [](String path) =>
      _images[path] ?? (throw StateError('Chưa nạp ảnh $path'));

  Future<void> _load(String path) async {
    final data = await _bundle.load('assets/art/$path');
    final codec = await ui.instantiateImageCodec(Uint8List.sublistView(data));
    final ui.Image image;
    try {
      image = (await codec.getNextFrame()).image;
    } finally {
      codec.dispose();
    }
    // Màn hình có thể đã đóng trong lúc chờ.
    if (_disposed) {
      image.dispose();
    } else {
      _images[path] = image;
    }
  }

  void dispose() {
    _disposed = true;
    for (final image in _images.values) {
      image.dispose();
    }
    _images.clear();
  }
}
