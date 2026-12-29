import 'dart:math';

import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/features/library/story_card.dart';
import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/pixel/future_view.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/strings.dart';
import 'package:flutter/services.dart';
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
    return AnnotatedRegion<SystemUiOverlayStyle>(
      value: SystemUiOverlayStyle.dark,
      child: Scaffold(
        body: FutureView(
          load: widget.repository.loadCatalog,
          errorText: Strings.loadFailed,
          builder: (context, catalog) {
            if (catalog.stories.isEmpty) {
              return const Center(child: Text(Strings.noStories));
            }
            return LayoutBuilder(
              builder: (context, constraints) =>
                  _list(context, constraints.biggest, catalog),
            );
          },
        ),
      ),
    );
  }

  Widget _list(BuildContext context, Size size, Catalog catalog) {
    final insets = MediaQuery.paddingOf(context);
    // Màn hình rộng: giữ khung dọc ở giữa, nhưng không hẹp quá khi cửa sổ thấp.
    final width = max(400.0, size.height * 0.6);
    final side = max(12.0, (size.width - width) / 2);
    return ListView(
      padding: EdgeInsets.fromLTRB(
        side,
        insets.top + 20,
        side,
        insets.bottom + 12,
      ),
      children: [
        Semantics(
          header: true,
          child: const Text(
            Strings.appName,
            textAlign: TextAlign.center,
            style: TextStyle(
              color: PixelColors.brown,
              fontSize: 28,
              fontWeight: FontWeight.bold,
            ),
          ),
        ),
        ..._section(Strings.oldTestament, catalog.of(Testament.oldTestament)),
        ..._section(Strings.newTestament, catalog.of(Testament.newTestament)),
      ],
    );
  }

  List<Widget> _section(String title, List<StorySummary> stories) => [
    if (stories.isNotEmpty) ...[
      _SectionHeading(title),
      for (final story in stories)
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: StoryCard(
            story: story,
            page: widget.progress.pageOf(story.id),
            finished: widget.progress.isFinished(story.id),
            onTap: () => _open(story.id),
          ),
        ),
    ],
  ];
}

class _SectionHeading extends StatelessWidget {
  const _SectionHeading(this.title);

  final String title;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(top: 16, bottom: 10),
    child: Row(
      children: [
        Container(width: 8, height: 8, color: PixelColors.brown),
        const SizedBox(width: 10),
        Semantics(
          header: true,
          child: Text(
            title,
            style: const TextStyle(
              color: PixelColors.brown,
              fontSize: 18,
              fontWeight: FontWeight.bold,
            ),
          ),
        ),
        const SizedBox(width: 10),
        Expanded(child: Container(height: 2, color: PixelColors.gold)),
      ],
    ),
  );
}
