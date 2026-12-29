import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/pixel/future_view.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/strings.dart';
import 'package:material_ui/material_ui.dart';

/// Danh sách truyện.
class LibraryScreen extends StatefulWidget {
  const LibraryScreen({
    required this.repository,
    required this.progress,
    required this.onOpenStory,
    super.key,
  });

  final StoryRepository repository;
  final ProgressStore progress;

  /// Hoàn tất khi người đọc quay lại danh sách.
  final Future<void> Function(String storyId) onOpenStory;

  @override
  State<LibraryScreen> createState() => _LibraryScreenState();
}

class _LibraryScreenState extends State<LibraryScreen> {
  Future<void> _open(String storyId) async {
    await widget.onOpenStory(storyId);
    if (mounted) setState(() {}); // có thể vừa đọc xong một truyện
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text(Strings.appName)),
      body: FutureView(
        load: widget.repository.loadCatalog,
        errorText: Strings.loadFailed,
        builder: (context, catalog) {
          if (catalog.stories.isEmpty) {
            return const Center(child: Text(Strings.noStories));
          }
          return ListView(
            children: [
              ..._section(
                Strings.oldTestament,
                catalog.of(Testament.oldTestament),
              ),
              ..._section(
                Strings.newTestament,
                catalog.of(Testament.newTestament),
              ),
            ],
          );
        },
      ),
    );
  }

  List<Widget> _section(String title, List<StorySummary> stories) => [
    if (stories.isNotEmpty) ...[
      Padding(
        padding: const EdgeInsets.fromLTRB(16, 24, 16, 8),
        child: Text(title, style: Theme.of(context).textTheme.titleLarge),
      ),
      for (final story in stories)
        ListTile(
          contentPadding: const EdgeInsets.symmetric(
            horizontal: 16,
            vertical: 8,
          ),
          leading: Image.asset(
            'assets/art/covers/${story.cover}.png',
            width: 48,
            height: 48,
            filterQuality: FilterQuality.none,
            excludeFromSemantics: true,
          ),
          title: Text(story.title),
          trailing: widget.progress.isFinished(story.id)
              ? const Icon(
                  Icons.check,
                  color: PixelColors.goldLight,
                  semanticLabel: Strings.finished,
                )
              : null,
          onTap: () => _open(story.id),
        ),
    ],
  ];
}
