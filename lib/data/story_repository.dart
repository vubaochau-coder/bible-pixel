import 'package:biblepixel/data/json_node.dart';
import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/models/character.dart';
import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/models/scene.dart';
import 'package:biblepixel/models/sprite.dart';
import 'package:biblepixel/models/story.dart';
import 'package:flutter/services.dart';

/// Nơi duy nhất biết định dạng JSON của nội dung.
///
/// Ném [ContentException] khi dữ liệu sai.
final class StoryRepository {
  const StoryRepository(this._bundle);

  static const int schemaVersion = 2;

  final AssetBundle _bundle;

  Future<Catalog> loadCatalog() async {
    final root = await _read('assets/catalog.json');
    root.allowOnly({'schemaVersion', 'stories'});
    return Catalog([for (final node in root['stories'].list) _summary(node)]);
  }

  Future<Story> loadStory(String id) async {
    final root = await _read('assets/stories/$id.json');
    root.allowOnly({'schemaVersion', 'id', 'title', 'reference', 'pages'});
    if (root['id'].string != id) root['id'].fail('phải trùng tên file "$id"');
    return Story(
      id: id,
      title: root['title'].string,
      reference: root['reference'].string,
      pages: [for (final node in root['pages'].list) _page(node)],
    );
  }

  Future<Map<String, Character>> loadCharacters() async {
    final root = await _read('assets/characters.json');
    root.allowOnly({'schemaVersion', 'characters'});
    return root['characters'].entries.map((id, node) {
      node.allowOnly({'name', 'avatar'});
      return MapEntry(
        id,
        Character(name: node['name'].string, avatar: node['avatar'].string),
      );
    });
  }

  Future<Map<String, SpriteSheet>> loadSprites() async {
    final root = await _read('assets/sprites.json');
    root.allowOnly({'schemaVersion', 'sprites'});
    return root['sprites'].entries.map((id, node) {
      node.allowOnly({'image', 'frameWidth', 'frameHeight', 'clips'});
      return MapEntry(
        id,
        SpriteSheet(
          image: node['image'].string,
          frameWidth: node['frameWidth'].integer,
          frameHeight: node['frameHeight'].integer,
          clips: node['clips'].entries.map(
            (name, frames) => MapEntry(
              name,
              SpriteClip([for (final frame in frames.list) frame.integer]),
            ),
          ),
        ),
      );
    });
  }

  Future<JsonNode> _read(String file) async {
    final root = JsonNode.parse(file, await _bundle.loadString(file));
    final version = root['schemaVersion'];
    if (version.integer != schemaVersion) {
      version.fail('app chỉ đọc được phiên bản $schemaVersion');
    }
    return root;
  }

  StorySummary _summary(JsonNode node) {
    node.allowOnly({
      'id',
      'title',
      'reference',
      'pageCount',
      'testament',
      'cover',
    });
    final testament = node['testament'];
    return StorySummary(
      id: node['id'].string,
      title: node['title'].string,
      reference: node['reference'].string,
      pageCount: node['pageCount'].integer,
      testament: switch (testament.string) {
        'old' => Testament.oldTestament,
        'new' => Testament.newTestament,
        final other => testament.fail('không có giao ước "$other"'),
      },
      cover: node['cover'].string,
    );
  }

  StoryPage _page(JsonNode node) {
    node.allowOnly({'verse', 'scene', 'text'});
    return StoryPage(
      verse: node['verse'].string,
      scene: _scene(node['scene']),
      text: _text(node['text']),
    );
  }

  Scene _scene(JsonNode node) {
    final type = node['type'];
    switch (type.string) {
      case 'chibi':
        node.allowOnly({'type', 'background', 'actors'});
        return ChibiScene(
          background: node['background'].string,
          actors: [for (final actor in node['actors'].list) _actor(actor)],
        );
      case 'panorama':
        node.allowOnly({'type', 'sprite', 'clip'});
        return PanoramaScene(
          sprite: node['sprite'].string,
          clip: node['clip'].string,
        );
      case final other:
        type.fail('không có loại cảnh "$other"');
    }
  }

  Actor _actor(JsonNode node) {
    node.allowOnly({'sprite', 'clip', 'x', 'y', 'flip', 'character'});
    return Actor(
      sprite: node['sprite'].string,
      clip: node['clip'].string,
      x: node['x'].integer,
      y: node['y'].integer,
      flip: node.has('flip') && node['flip'].boolean,
      character: node.has('character') ? node['character'].string : null,
    );
  }

  PageText _text(JsonNode node) {
    final type = node['type'];
    switch (type.string) {
      case 'narration':
        node.allowOnly({'type', 'title', 'body'});
        return Narration(
          node['body'].string,
          title: node.has('title') ? node['title'].string : null,
        );
      case 'dialogue':
        node.allowOnly({'type', 'character', 'body'});
        return Dialogue(
          node['body'].string,
          characterId: node['character'].string,
        );
      case 'divine':
        node.allowOnly({'type', 'body'});
        return DivineSpeech(node['body'].string);
      case final other:
        type.fail('không có loại chữ "$other"');
    }
  }
}
