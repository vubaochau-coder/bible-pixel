import 'package:biblepixel/models/scene.dart';
import 'package:biblepixel/models/sprite.dart';
import 'package:biblepixel/pixel/pixel_scale.dart';
import 'package:biblepixel/pixel/sprite_cache.dart';
import 'package:flutter/scheduler.dart';
import 'package:flutter/widgets.dart';

String _backgroundPath(String id) => 'backgrounds/$id.png';

/// Mọi ảnh cần nạp trước khi vẽ [scene].
Iterable<String> sceneImages(Scene scene, Map<String, SpriteSheet> sprites) =>
    switch (scene) {
      ChibiScene(:final background, :final actors) => [
        _backgroundPath(background),
        for (final actor in actors) sprites[actor.sprite]!.image,
      ],
      PanoramaScene(:final sprite) => [sprites[sprite]!.image],
    };

/// Vẽ một cảnh, phủ kín vùng được giao.
class SceneView extends StatefulWidget {
  const SceneView({
    required this.scene,
    required this.sprites,
    required this.images,
    super.key,
  });

  static const int framesPerSecond = 6;

  final Scene scene;
  final Map<String, SpriteSheet> sprites;
  final SpriteCache images;

  @override
  State<SceneView> createState() => _SceneViewState();
}

class _SceneViewState extends State<SceneView>
    with SingleTickerProviderStateMixin {
  late final Ticker _ticker;

  // Chỉ vẽ lại khi đổi khung hình, không phải ở mọi nhịp của màn hình.
  final ValueNotifier<int> _frame = ValueNotifier(0);

  @override
  void initState() {
    super.initState();
    _ticker = createTicker((elapsed) {
      _frame.value =
          elapsed.inMilliseconds *
          SceneView.framesPerSecond ~/
          Duration.millisecondsPerSecond;
    });
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (MediaQuery.disableAnimationsOf(context)) {
      _ticker.stop();
      _frame.value = 0;
    } else if (!_ticker.isActive) {
      _ticker.start();
    }
  }

  @override
  void dispose() {
    _ticker.dispose();
    _frame.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return RepaintBoundary(
      child: ClipRect(
        child: CustomPaint(
          size: Size.infinite,
          painter: ScenePainter(
            scene: widget.scene,
            sprites: widget.sprites,
            images: widget.images,
            frame: _frame,
            pixelRatio: MediaQuery.devicePixelRatioOf(context),
          ),
        ),
      ),
    );
  }
}

class ScenePainter extends CustomPainter {
  ScenePainter({
    required this.scene,
    required this.sprites,
    required this.images,
    required this.frame,
    required this.pixelRatio,
  }) : super(repaint: frame);

  final Scene scene;
  final Map<String, SpriteSheet> sprites;
  final SpriteCache images;
  final ValueNotifier<int> frame;
  final double pixelRatio;

  static final Paint _paint = Paint()
    ..filterQuality = FilterQuality.none
    ..isAntiAlias = false;

  @override
  void paint(Canvas canvas, Size size) {
    final (artWidth, artHeight) = switch (scene) {
      ChibiScene() => (ChibiScene.width, ChibiScene.height),
      PanoramaScene() => (PanoramaScene.width, PanoramaScene.height),
    };
    final scale = PixelScale.cover(
      artWidth: artWidth,
      artHeight: artHeight,
      viewWidth: (size.width * pixelRatio).round(),
      viewHeight: (size.height * pixelRatio).round(),
    );

    // Từ đây trở đi, một đơn vị là một pixel của tranh gốc.
    canvas
      ..scale(1 / pixelRatio)
      ..translate(scale.left.toDouble(), scale.top.toDouble())
      ..scale(scale.factor.toDouble());

    switch (scene) {
      case ChibiScene(:final background, :final actors):
        canvas.drawImage(
          images[_backgroundPath(background)],
          Offset.zero,
          _paint,
        );
        // Ai đứng thấp hơn trên màn hình thì ở gần hơn, vẽ sau.
        final sorted = [...actors]..sort((a, b) => a.y.compareTo(b.y));
        for (final actor in sorted) {
          final sprite = sprites[actor.sprite]!;
          canvas
            ..save()
            ..translate(actor.x.toDouble(), actor.y.toDouble());
          if (actor.flip) canvas.scale(-1, 1);
          canvas.translate(
            -sprite.frameWidth / 2,
            -sprite.frameHeight.toDouble(),
          );
          _drawFrame(canvas, sprite, actor.clip);
          canvas.restore();
        }
      case PanoramaScene(:final sprite, :final clip):
        _drawFrame(canvas, sprites[sprite]!, clip);
    }
  }

  void _drawFrame(Canvas canvas, SpriteSheet sprite, String clip) {
    final frames = sprite.clips[clip]!.frames;
    final index = frames[frame.value % frames.length];
    final size = Size(
      sprite.frameWidth.toDouble(),
      sprite.frameHeight.toDouble(),
    );
    canvas.drawImageRect(
      images[sprite.image],
      Offset(size.width * index, 0) & size,
      Offset.zero & size,
      _paint,
    );
  }

  @override
  bool shouldRepaint(ScenePainter old) =>
      old.scene != scene ||
      old.pixelRatio != pixelRatio ||
      old.sprites != sprites ||
      old.images != images;
}
