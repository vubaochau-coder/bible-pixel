import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/features/library/library_screen.dart';
import 'package:biblepixel/features/reader/reader_screen.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/pixel/sprite_cache.dart';
import 'package:biblepixel/strings.dart';
import 'package:material_ui/material_ui.dart';

class BiblePixelApp extends StatelessWidget {
  const BiblePixelApp({
    required this.bundle,
    required this.progress,
    super.key,
  });

  final AssetBundle bundle;
  final ProgressStore progress;

  @override
  Widget build(BuildContext context) {
    final repository = StoryRepository(bundle);
    return DefaultAssetBundle(
      bundle: bundle,
      child: MaterialApp(
        title: Strings.appName,
        theme: ThemeData(
          fontFamily: 'BeVietnamPro',
          colorScheme: ColorScheme.fromSeed(
            seedColor: PixelColors.orange,
            brightness: Brightness.dark,
            surface: PixelColors.navy,
          ),
        ),
        home: Builder(
          builder: (context) => LibraryScreen(
            repository: repository,
            progress: progress,
            onOpenStory: (id) => Navigator.of(context).push(
              MaterialPageRoute<void>(
                builder: (_) => ReaderScreen(
                  storyId: id,
                  repository: repository,
                  progress: progress,
                  images: SpriteCache(bundle),
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
