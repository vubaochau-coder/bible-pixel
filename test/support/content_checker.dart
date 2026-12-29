import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/models/scene.dart';
import 'package:biblepixel/models/sprite.dart';
import 'package:biblepixel/models/story.dart';
import 'package:flutter/services.dart';

/// Kiểm tra toàn bộ nội dung theo quy tắc trong KIM_CHI_NAM.md.
///
/// Trả về danh sách lỗi. JSON sai định dạng thì ném `ContentException`.
Future<List<String>> checkContent(AssetBundle bundle) async {
  final checker = _Checker(bundle);
  await checker.run();
  return checker.errors;
}

const _maxWordsPerPage = 25;
const _minPages = 5;
const _maxPages = 10;
const _maxFrames = 8;
final _idPattern = RegExp(r'^[a-z][a-z0-9_]*$');

class _Checker {
  _Checker(this.bundle);

  final AssetBundle bundle;
  final List<String> errors = [];
  late final Map<String, SpriteSheet> sprites;

  Future<void> run() async {
    final repository = StoryRepository(bundle);
    final catalog = await repository.loadCatalog();
    final characters = await repository.loadCharacters();
    sprites = await repository.loadSprites();

    for (final MapEntry(key: id, value: sprite) in sprites.entries) {
      await _checkSprite(id, sprite);
    }
    for (final MapEntry(key: id, value: character) in characters.entries) {
      _checkId('nhân vật', id);
      await _checkImage(
        'nhân vật $id',
        'avatars/${character.avatar}.png',
        48,
        48,
      );
    }

    final seen = <String>{};
    for (final summary in catalog.stories) {
      final id = summary.id;
      _checkId('truyện', id);
      if (!seen.add(id)) errors.add('catalog: trùng id "$id"');
      await _checkImage('truyện $id', 'covers/${summary.cover}.png', 48, 48);

      final story = await repository.loadStory(id);
      if (story.title != summary.title) {
        errors.add('$id: tên truyện khác tên trong catalog');
      }
      if (story.reference != summary.reference) {
        errors.add('$id: nguồn khác nguồn trong catalog');
      }
      if (story.pages.length != summary.pageCount) {
        errors.add(
          '$id: catalog ghi ${summary.pageCount} trang, '
          'truyện có ${story.pages.length}',
        );
      }
      if (story.pages.length < _minPages || story.pages.length > _maxPages) {
        errors.add(
          '$id: có ${story.pages.length} trang, phải từ $_minPages đến $_maxPages',
        );
      }
      for (final (i, page) in story.pages.indexed) {
        final where = '$id trang ${i + 1}';
        final words = page.text.body.trim().split(RegExp(r'\s+')).length;
        if (words > _maxWordsPerPage) {
          errors.add('$where: $words từ, tối đa $_maxWordsPerPage');
        }
        if (page.text case Dialogue(:final characterId)
            when !characters.containsKey(characterId)) {
          errors.add('$where: không có nhân vật "$characterId"');
        }
        _checkSpeaker(where, page, characters.keys);
        await _checkScene(where, page.scene);
      }
    }
  }

  /// Người nói trong cảnh chibi phải có mặt đúng một lần, để mũi tên chỉ đúng.
  void _checkSpeaker(String where, StoryPage page, Iterable<String> known) {
    final scene = page.scene;
    if (scene is! ChibiScene) return;
    final present = [for (final actor in scene.actors) ?actor.character];
    for (final id in present) {
      if (!known.contains(id)) {
        errors.add('$where: actor gắn với nhân vật lạ "$id"');
      }
    }
    if (page.text case Dialogue(:final characterId)) {
      final count = present.where((id) => id == characterId).length;
      if (count != 1) {
        errors.add(
          '$where: "$characterId" đang nói phải gắn với đúng một actor, '
          'hiện có $count',
        );
      }
    }
  }

  void _checkId(String kind, String id) {
    if (!_idPattern.hasMatch(id)) {
      errors.add('$kind "$id": id phải là snake_case');
    }
  }

  Future<void> _checkSprite(String id, SpriteSheet sprite) async {
    final where = 'sprite $id';
    _checkId('sprite', id);
    final SpriteSheet(:frameWidth, :frameHeight) = sprite;
    if (frameWidth <= 0 || frameHeight <= 0) {
      errors.add('$where: cỡ khung hình phải lớn hơn 0');
      return;
    }
    final size = await _imageSize(where, sprite.image);
    if (size == null) return;
    final (width, height) = size;
    if (height != frameHeight || width % frameWidth != 0) {
      errors.add('$where: ảnh $width×$height không khớp khung hình');
      return;
    }
    if (sprite.clips.isEmpty) errors.add('$where: chưa có clip nào');
    final count = width ~/ frameWidth;
    for (final MapEntry(key: name, value: clip) in sprite.clips.entries) {
      if (clip.frames.isEmpty || clip.frames.length > _maxFrames) {
        errors.add('$where.$name: phải có 1–$_maxFrames khung hình');
      }
      if (clip.frames.any((frame) => frame < 0 || frame >= count)) {
        errors.add('$where.$name: ảnh chỉ có $count khung hình');
      }
    }
  }

  Future<void> _checkScene(String where, Scene scene) async {
    switch (scene) {
      case ChibiScene(:final background, :final actors):
        await _checkImage(
          where,
          'backgrounds/$background.png',
          ChibiScene.width,
          ChibiScene.height,
        );
        for (final actor in actors) {
          final sprite = _findSprite(where, actor.sprite, actor.clip);
          if (sprite != null &&
              (sprite.frameWidth % 8 != 0 || sprite.frameHeight % 8 != 0)) {
            errors.add(
              '$where: khung hình "${actor.sprite}" phải là bội của 8',
            );
          }
          if (actor.x < 0 ||
              actor.x > ChibiScene.width ||
              actor.y < 0 ||
              actor.y > ChibiScene.height) {
            errors.add('$where: "${actor.sprite}" đứng ngoài cảnh');
          }
        }
      case PanoramaScene(sprite: final id, :final clip):
        final sprite = _findSprite(where, id, clip);
        if (sprite != null &&
            (sprite.frameWidth != PanoramaScene.width ||
                sprite.frameHeight != PanoramaScene.height)) {
          errors.add('$where: tranh toàn cảnh "$id" sai kích thước');
        }
    }
  }

  SpriteSheet? _findSprite(String where, String id, String clip) {
    final sprite = sprites[id];
    if (sprite == null) {
      errors.add('$where: không có sprite "$id"');
    } else if (!sprite.clips.containsKey(clip)) {
      errors.add('$where: sprite "$id" không có clip "$clip"');
    }
    return sprite;
  }

  Future<void> _checkImage(
    String where,
    String image,
    int width,
    int height,
  ) async {
    final size = await _imageSize(where, image);
    if (size != null && size != (width, height)) {
      errors.add('$where: $image phải là $width×$height');
    }
  }

  /// Đọc kích thước từ phần đầu file PNG.
  Future<(int, int)?> _imageSize(String where, String image) async {
    final ByteData data;
    try {
      data = await bundle.load('assets/art/$image');
    } on Object {
      errors.add('$where: không tìm thấy ảnh $image');
      return null;
    }
    if (data.lengthInBytes < 24 || data.getUint32(0) != 0x89504E47) {
      errors.add('$where: $image không phải file PNG');
      return null;
    }
    return (data.getUint32(16), data.getUint32(20));
  }
}
