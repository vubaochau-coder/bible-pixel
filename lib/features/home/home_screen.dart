import 'dart:math';

import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/models/scene.dart';
import 'package:biblepixel/models/sprite.dart';
import 'package:biblepixel/pixel/future_view.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/pixel/scene_view.dart';
import 'package:biblepixel/pixel/sprite_cache.dart';
import 'package:biblepixel/strings.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

/// Trang chủ: tên app trên một tranh toàn màn hình và hai nút vào
/// danh sách truyện Cựu Ước, Tân Ước.
class HomeScreen extends StatefulWidget {
  const HomeScreen({
    required this.repository,
    required this.images,
    required this.onOpenTestament,
    super.key,
  });

  final StoryRepository repository;

  /// Trang chủ giữ và giải phóng bộ ảnh này.
  final SpriteCache images;
  final ValueChanged<Testament> onOpenTestament;

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  static const _scene = PanoramaScene(sprite: 'home', clip: 'loop');

  // `app.dart` có thể dựng lại và đưa bộ ảnh khác; chỉ dùng bộ đầu tiên.
  late final SpriteCache _images = widget.images;

  Future<Map<String, SpriteSheet>> _load() async {
    final sprites = await widget.repository.loadSprites();
    await _images.load(sceneImages(_scene, sprites));
    return sprites;
  }

  @override
  void dispose() {
    _images.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return AnnotatedRegion<SystemUiOverlayStyle>(
      value: SystemUiOverlayStyle.light,
      child: Scaffold(
        body: LayoutBuilder(
          builder: (context, constraints) => Center(
            child: SizedBox(
              // Màn hình rộng: giữ khung dọc ở giữa.
              width: min(constraints.maxWidth, constraints.maxHeight * 0.6),
              height: constraints.maxHeight,
              child: Stack(
                fit: StackFit.expand,
                children: [
                  // Tranh hỏng thì vẫn vào đọc truyện được.
                  FutureView(
                    load: _load,
                    errorText: Strings.homeLoadFailed,
                    loading: const SizedBox.shrink(),
                    builder: (context, sprites) => SceneView(
                      scene: _scene,
                      sprites: sprites,
                      images: _images,
                    ),
                  ),
                  SafeArea(
                    minimum: const EdgeInsets.all(16),
                    child: Column(
                      children: [
                        // Tên nằm trong khoảng trời phía trên thập giá.
                        SizedBox(
                          height: constraints.maxHeight * 0.26,
                          child: const FittedBox(
                            fit: BoxFit.scaleDown,
                            child: _Title(),
                          ),
                        ),
                        const Spacer(),
                        _buttons(),
                        SizedBox(height: constraints.maxHeight * 0.02),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }

  Widget _buttons() => Row(
    children: [
      Expanded(
        child: PixelBannerButton(
          label: Strings.oldTestament,
          badge: 'home/old_testament.png',
          color: PixelColors.red,
          onPressed: () => widget.onOpenTestament(Testament.oldTestament),
        ),
      ),
      const SizedBox(width: 12),
      Expanded(
        child: PixelBannerButton(
          label: Strings.newTestament,
          badge: 'home/new_testament.png',
          color: PixelColors.blue,
          onPressed: () => widget.onOpenTestament(Testament.newTestament),
        ),
      ),
    ],
  );
}

class _Title extends StatelessWidget {
  const _Title();

  /// Viền đen quanh chữ, dày hơn ở cạnh dưới.
  static List<Shadow> _outline(double width) => [
    for (final x in [-1, 0, 1])
      for (final y in [-1.0, 0.0, 1.0, 2.0])
        Shadow(color: PixelColors.ink, offset: Offset(x * width, y * width)),
  ];

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        Semantics(
          header: true,
          child: Text(
            Strings.appName,
            style: TextStyle(
              color: PixelColors.goldLight,
              fontSize: 52,
              height: 1.2,
              fontWeight: FontWeight.bold,
              shadows: _outline(2.5),
            ),
          ),
        ),
        const SizedBox(height: 4),
        Text(
          Strings.tagline,
          style: TextStyle(
            color: PixelColors.text,
            fontSize: 17,
            fontWeight: FontWeight.bold,
            shadows: _outline(1.2),
          ),
        ),
      ],
    );
  }
}
