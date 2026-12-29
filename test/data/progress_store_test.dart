import 'package:biblepixel/data/progress_store.dart';
import 'package:flutter_test/flutter_test.dart';

import '../support/memory_progress.dart';

void main() {
  test('nhớ trang dở và truyện đã đọc sau khi mở lại app', () async {
    final store = await memoryProgress();
    expect(store.pageOf('a'), 0);
    await store.savePage('a', 3);
    await store.savePage('b', 2);
    await store.markFinished('b');

    final reopened = await ProgressStore.open();
    expect(reopened.pageOf('a'), 3);
    expect(reopened.isFinished('a'), isFalse);
    expect(reopened.isFinished('b'), isTrue);
    expect(reopened.pageOf('b'), 0);
  });
}
