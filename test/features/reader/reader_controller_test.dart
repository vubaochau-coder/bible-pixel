import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/features/reader/reader_controller.dart';
import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/models/scene.dart';
import 'package:biblepixel/models/story.dart';
import 'package:flutter_test/flutter_test.dart';

import '../../support/memory_progress.dart';

void main() {
  late ProgressStore progress;
  setUp(() async => progress = await memoryProgress());

  final story = Story(
    id: 's',
    title: 'Truyện',
    reference: 'St 1',
    pages: [
      for (var i = 0; i < 3; i++)
        StoryPage(
          verse: 'St 1,$i',
          scene: const PanoramaScene(sprite: 'x', clip: 'y'),
          text: Narration('$i'),
        ),
    ],
  );
  ReaderController open() => ReaderController(story: story, progress: progress);

  test('dừng ở trang đầu và trang cuối', () {
    final reader = open();
    expect(reader.isFirst, isTrue);
    reader.previous();
    expect(reader.index, 0);
    reader
      ..next()
      ..next();
    expect(reader.isLast, isTrue);
    reader.next();
    expect(reader.index, 2);
  });

  test('mở lại đúng trang đang dở', () {
    open().next();
    expect(open().index, 1);
  });

  test('đọc xong thì lần sau bắt đầu lại', () async {
    open()
      ..next()
      ..next();
    await open().finish();
    expect(progress.isFinished('s'), isTrue);
    expect(open().index, 0);
  });

  test('truyện ngắn lại sau khi cập nhật thì không vượt trang cuối', () async {
    await progress.savePage('s', 9);
    expect(open().index, 2);
  });
}
