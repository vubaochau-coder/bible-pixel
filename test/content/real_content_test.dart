import 'package:biblepixel/data/story_repository.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';

import '../support/content_checker.dart';

/// Chạy trên nội dung thật sẽ đóng gói vào app.
void main() {
  TestWidgetsFlutterBinding.ensureInitialized();

  test('mọi truyện đều đúng quy tắc', () async {
    expect(await checkContent(rootBundle), isEmpty);
  });

  test('mọi file truyện đều có trong catalog', () async {
    final manifest = await AssetManifest.loadFromAssetBundle(rootBundle);
    final files = manifest.listAssets().where(
      (path) => path.startsWith('assets/stories/') && path.endsWith('.json'),
    );
    final catalog = await StoryRepository(rootBundle).loadCatalog();
    expect(
      files,
      unorderedEquals([
        for (final story in catalog.stories) 'assets/stories/${story.id}.json',
      ]),
    );
  });
}
