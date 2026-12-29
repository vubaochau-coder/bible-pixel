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

/// Danh sách truyện của một phần Kinh Thánh.
class LibraryScreen extends StatefulWidget {
  const LibraryScreen({
    required this.testament,
    required this.repository,
    required this.progress,
    required this.onOpenStory,
    super.key,
  });

  final Testament testament;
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
      value: SystemUiOverlayStyle.light,
      child: Scaffold(
        body: LayoutBuilder(
          builder: (context, constraints) {
            final size = constraints.biggest;
            // Màn hình rộng: giữ khung dọc ở giữa, nhưng không hẹp quá khi cửa
            // sổ thấp.
            final width = max(400.0, size.height * 0.6);
            final side = max(12.0, (size.width - width) / 2);
            final insets = MediaQuery.paddingOf(context);
            return Column(
              children: [
                Padding(
                  padding: EdgeInsets.fromLTRB(side, insets.top + 12, side, 12),
                  child: _header(context),
                ),
                Expanded(
                  child: FutureView(
                    load: widget.repository.loadCatalog,
                    errorText: Strings.loadFailed,
                    builder: (context, catalog) => _list(
                      catalog.of(widget.testament),
                      EdgeInsets.fromLTRB(side, 4, side, insets.bottom + 12),
                    ),
                  ),
                ),
              ],
            );
          },
        ),
      ),
    );
  }

  Widget _header(BuildContext context) => Row(
    children: [
      PixelButton(
        icon: PixelIcon.back,
        label: Strings.backToHome,
        onPressed: () => Navigator.of(context).pop(),
      ),
      Expanded(
        child: Semantics(
          header: true,
          child: Text(
            switch (widget.testament) {
              Testament.oldTestament => Strings.oldTestament,
              Testament.newTestament => Strings.newTestament,
            },
            textAlign: TextAlign.center,
            style: const TextStyle(
              color: PixelColors.text,
              fontSize: 28,
              fontWeight: FontWeight.bold,
            ),
          ),
        ),
      ),
      const SizedBox(width: 48), // cân với nút, để chữ nằm giữa
    ],
  );

  Widget _list(List<StorySummary> stories, EdgeInsets padding) {
    if (stories.isEmpty) {
      return ListView(
        padding: padding,
        children: const [
          PixelPanel(
            color: PixelColors.paper,
            child: Text(
              Strings.noStories,
              textAlign: TextAlign.center,
              style: TextStyle(color: PixelColors.lightText, fontSize: 18),
            ),
          ),
        ],
      );
    }
    return ListView(
      padding: padding,
      children: [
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
    );
  }
}
