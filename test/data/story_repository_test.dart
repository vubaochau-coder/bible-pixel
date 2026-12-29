import 'package:biblepixel/data/json_node.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/models/scene.dart';
import 'package:flutter_test/flutter_test.dart';

import '../support/fake_bundle.dart';
import '../support/sample_content.dart';

void main() {
  late SampleContent content;
  setUp(() => content = SampleContent());

  StoryRepository repository() => StoryRepository(content.bundle());
  Matcher failsAt(String file, String path) => throwsA(
    isA<ContentException>()
        .having((e) => e.file, 'file', file)
        .having((e) => e.path, 'path', path),
  );
  const storyFile = 'assets/stories/burning_bush.json';

  test('đọc danh sách truyện', () async {
    final catalog = await repository().loadCatalog();
    final story = catalog.of(Testament.oldTestament).single;
    expect(story.title, 'Bụi gai bốc cháy');
    expect(story.reference, 'Xuất Hành 3,1-12');
    expect(story.pageCount, 5);
    expect(catalog.of(Testament.newTestament), isEmpty);
  });

  test('đọc đủ mọi loại cảnh và chữ', () async {
    final story = await repository().loadStory('burning_bush');
    expect(story.reference, 'Xuất Hành 3,1-12');

    final scene = story.pages[0].scene as ChibiScene;
    expect(scene.background, 'desert');
    final actor = scene.actors.single;
    expect(
      (actor.sprite, actor.clip, actor.x, actor.y),
      ('moses', 'idle', 36, 72),
    );
    expect(actor.flip, isTrue);
    expect(actor.character, 'moses');
    expect((story.pages[0].text as Narration).title, 'Bụi gai bốc cháy');
    expect((story.pages[1].text as Dialogue).characterId, 'moses');
    expect((story.pages[2].scene as PanoramaScene).sprite, 'bush_night');
    expect(story.pages[2].text, isA<DivineSpeech>());
    expect((story.pages[4].text as Narration).title, isNull);
  });

  test('đọc nhân vật và sprite', () async {
    expect((await repository().loadCharacters())['moses']!.name, 'Mô-sê');
    final sprite = (await repository().loadSprites())['moses']!;
    expect(sprite.frameWidth, 24);
    expect(sprite.clips['idle']!.frames, [0, 1]);
  });

  group('báo lỗi đúng vị trí khi', () {
    test('thiếu trường', () {
      content.pages[1].remove('verse');
      expect(
        repository().loadStory('burning_bush'),
        failsAt(storyFile, 'pages[1].verse'),
      );
    });

    test('sai kiểu', () {
      content.actor(0)['x'] = '36';
      expect(
        repository().loadStory('burning_bush'),
        failsAt(storyFile, 'pages[0].scene.actors[0].x'),
      );
    });

    test('gõ sai tên trường', () {
      content.actor(0)['filp'] = true;
      expect(
        repository().loadStory('burning_bush'),
        failsAt(storyFile, 'pages[0].scene.actors[0]'),
      );
    });

    test('loại cảnh lạ', () {
      content.scene(0)['type'] = 'video';
      expect(
        repository().loadStory('burning_bush'),
        failsAt(storyFile, 'pages[0].scene.type'),
      );
    });

    test('id khác tên file', () {
      content.story['id'] = 'other';
      expect(repository().loadStory('burning_bush'), failsAt(storyFile, 'id'));
    });

    test('schemaVersion khác', () {
      content.catalog['schemaVersion'] = 1;
      expect(
        repository().loadCatalog(),
        failsAt('assets/catalog.json', 'schemaVersion'),
      );
    });

    test('JSON hỏng', () {
      final broken = StoryRepository(FakeBundle({'assets/catalog.json': '{'}));
      expect(broken.loadCatalog(), failsAt('assets/catalog.json', ''));
    });
  });
}
