import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/features/home/home_screen.dart';
import 'package:biblepixel/features/library/library_screen.dart';
import 'package:biblepixel/features/reader/reader_screen.dart';
import 'package:biblepixel/models/catalog.dart';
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
            surface: PixelColors.sky,
          ),
        ),
        home: Builder(
          builder: (context) => HomeScreen(
            repository: repository,
            images: SpriteCache(bundle),
            onOpenTestament: (testament) =>
                _openLibrary(context, repository, testament),
          ),
        ),
      ),
    );
  }

  Future<void> _openLibrary(
    BuildContext context,
    StoryRepository repository,
    Testament testament,
  ) => Navigator.of(context).push(
    MaterialPageRoute<void>(
      builder: (context) => LibraryScreen(
        testament: testament,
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
  );
}
