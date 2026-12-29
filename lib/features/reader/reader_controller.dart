import 'dart:async';

import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/models/story.dart';
import 'package:flutter/foundation.dart';

/// Trang đang đọc của một truyện.
class ReaderController extends ChangeNotifier {
  ReaderController({required this.story, required ProgressStore progress})
    : _progress = progress,
      // Bản cập nhật có thể làm truyện ngắn lại.
      _index = progress.pageOf(story.id).clamp(0, story.pages.length - 1);

  final Story story;
  final ProgressStore _progress;
  int _index;

  int get index => _index;
  StoryPage get page => story.pages[_index];
  bool get isFirst => _index == 0;
  bool get isLast => _index == story.pages.length - 1;

  void next() {
    if (!isLast) _goTo(_index + 1);
  }

  void previous() {
    if (!isFirst) _goTo(_index - 1);
  }

  Future<void> finish() => _progress.markFinished(story.id);

  void _goTo(int index) {
    _index = index;
    unawaited(_progress.savePage(story.id, index));
    notifyListeners();
  }
}
