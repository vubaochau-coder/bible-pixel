import 'dart:math';

import 'package:biblepixel/data/progress_store.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/features/reader/page_text_box.dart';
import 'package:biblepixel/features/reader/reader_controller.dart';
import 'package:biblepixel/models/character.dart';
import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/models/sprite.dart';
import 'package:biblepixel/pixel/future_view.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/pixel/scene_view.dart';
import 'package:biblepixel/pixel/sprite_cache.dart';
import 'package:biblepixel/strings.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

/// Màn đọc một truyện. Tự đóng khi đọc xong.
class ReaderScreen extends StatefulWidget {
  const ReaderScreen({
    required this.storyId,
    required this.repository,
    required this.progress,
    required this.images,
    super.key,
  });

  final String storyId;
  final StoryRepository repository;
  final ProgressStore progress;

  /// Màn đọc giữ và giải phóng bộ ảnh này.
  final SpriteCache images;

  @override
  State<ReaderScreen> createState() => _ReaderScreenState();
}

typedef _Content = ({
  ReaderController controller,
  Map<String, Character> characters,
  Map<String, SpriteSheet> sprites,
});

class _ReaderScreenState extends State<ReaderScreen> {
  ReaderController? _controller;

  Future<_Content> _load() async {
    final repository = widget.repository;
    final (story, characters, sprites) = await (
      repository.loadStory(widget.storyId),
      repository.loadCharacters(),
      repository.loadSprites(),
    ).wait;
    // Nạp hết ảnh của truyện để sang trang không bị chớp.
    await widget.images.load([
      for (final page in story.pages) ...[
        ...sceneImages(page.scene, sprites),
        if (page.text case Dialogue(:final characterId))
          avatarPath(characters[characterId]!),
      ],
    ]);
    final controller = ReaderController(
      story: story,
      progress: widget.progress,
    );
    _controller = controller;
    return (controller: controller, characters: characters, sprites: sprites);
  }

  @override
  void dispose() {
    _controller?.dispose();
    widget.images.dispose();
    super.dispose();
  }

  Future<void> _finish(ReaderController controller) async {
    final navigator = Navigator.of(context);
    await controller.finish();
    if (mounted) navigator.pop();
  }

  @override
  Widget build(BuildContext context) {
    return AnnotatedRegion<SystemUiOverlayStyle>(
      value: SystemUiOverlayStyle.light,
      child: Scaffold(
        body: FutureView(
          load: _load,
          errorText: Strings.storyLoadFailed,
          builder: (context, content) => ListenableBuilder(
            listenable: content.controller,
            builder: (context, _) => _reader(context, content),
          ),
        ),
      ),
    );
  }

  Widget _reader(BuildContext context, _Content content) {
    final controller = content.controller;
    final page = controller.page;
    final insets = MediaQuery.paddingOf(context);
    return LayoutBuilder(
      builder: (context, constraints) {
        // Màn hình rộng: giữ khung dọc ở giữa.
        final width = min(constraints.maxWidth, constraints.maxHeight * 0.6);
        final panelMin = 256 + insets.bottom;
        final sceneHeight = min(
          width * 4 / 3,
          max(0.0, constraints.maxHeight - panelMin),
        );
        return Center(
          child: SizedBox(
            width: width,
            child: GestureDetector(
              onHorizontalDragEnd: (details) {
                final velocity = details.primaryVelocity ?? 0;
                if (velocity < 0) controller.next();
                if (velocity > 0) controller.previous();
              },
              child: Column(
                children: [
                  SizedBox(
                    height: sceneHeight,
                    child: Stack(
                      children: [
                        Positioned.fill(
                          child: SceneView(
                            scene: page.scene,
                            sprites: content.sprites,
                            images: widget.images,
                            speaker: switch (page.text) {
                              Dialogue(:final characterId) => characterId,
                              Narration() || DivineSpeech() => null,
                            },
                          ),
                        ),
                        Positioned(
                          top: insets.top + 8,
                          left: 8,
                          child: PixelButton(
                            icon: PixelIcon.close,
                            label: Strings.closeStory,
                            onPressed: () => Navigator.of(context).pop(),
                          ),
                        ),
                      ],
                    ),
                  ),
                  Expanded(
                    child: Padding(
                      padding: EdgeInsets.only(bottom: insets.bottom),
                      child: PageTextBox(
                        text: page.text,
                        characters: content.characters,
                        images: widget.images,
                        footer: _footer(controller),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
        );
      },
    );
  }

  Widget _footer(ReaderController controller) => Row(
    children: [
      PixelButton(
        icon: PixelIcon.back,
        label: Strings.previousPage,
        onPressed: controller.isFirst ? null : controller.previous,
      ),
      Expanded(
        child: Semantics(
          label: Strings.pageOf(
            controller.index + 1,
            controller.story.pages.length,
          ),
          child: Wrap(
            alignment: WrapAlignment.center,
            spacing: 6,
            runSpacing: 6,
            children: [
              for (var i = 0; i < controller.story.pages.length; i++)
                Container(
                  width: 8,
                  height: 8,
                  color: i == controller.index
                      ? PixelColors.orange
                      : const Color(0xFF7682A8),
                ),
            ],
          ),
        ),
      ),
      PixelButton(
        icon: controller.isLast ? PixelIcon.done : PixelIcon.next,
        label: controller.isLast ? Strings.finishStory : Strings.nextPage,
        color: PixelColors.orange,
        width: 88,
        onPressed: controller.isLast
            ? () => _finish(controller)
            : controller.next,
      ),
    ],
  );
}
