import 'dart:math';

import 'package:flutter/widgets.dart';

abstract final class PixelColors {
  static const ink = Color(0xFF1A1024);
  static const navy = Color(0xFF18213F);
  static const gold = Color(0xFFC98A3C);
  static const goldLight = Color(0xFFF0C26A);
  static const text = Color(0xFFFBF1DC);
  static const light = Color(0xFFFFF1C9);
  static const lightText = Color(0xFF4A2A12);
  static const divineHeading = Color(0xFF9A4A12);
  static const orange = Color(0xFFE0963A);
  static const blue = Color(0xFF2F4A78);
}

/// Khung viền vàng có bốn góc vuông.
class PixelPanel extends StatelessWidget {
  const PixelPanel({
    required this.child,
    this.color = PixelColors.navy,
    this.radiant = false,
    super.key,
  });

  final Widget child;
  final Color color;

  /// Viền sáng dày hơn và tia sáng toả từ trên xuống, cho lời Thiên Chúa.
  final bool radiant;

  @override
  Widget build(BuildContext context) {
    return CustomPaint(
      painter: _PanelPainter(color, radiant: radiant),
      child: Padding(padding: const EdgeInsets.all(16), child: child),
    );
  }
}

class _PanelPainter extends CustomPainter {
  const _PanelPainter(this.color, {required this.radiant});

  final Color color;
  final bool radiant;

  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()..isAntiAlias = false;
    final outer = Offset.zero & size;
    void fill(Rect rect, Color color) =>
        canvas.drawRect(rect, paint..color = color);

    fill(outer, PixelColors.ink);
    fill(outer.deflate(4), PixelColors.gold);
    fill(outer.deflate(6), PixelColors.ink);
    fill(outer.deflate(8), color);
    if (radiant) _paintLight(canvas, outer.deflate(8));
    const corner = Size(10, 10);
    for (final at in [
      const Offset(4, 4),
      Offset(size.width - 14, 4),
      Offset(4, size.height - 14),
      Offset(size.width - 14, size.height - 14),
    ]) {
      fill(at & corner, PixelColors.gold);
      fill((at & corner).deflate(3), PixelColors.goldLight);
    }
  }

  @override
  bool shouldRepaint(_PanelPainter old) =>
      old.color != color || old.radiant != radiant;

  void _paintLight(Canvas canvas, Rect inner) {
    const ray = Color(0xFFFFE08A);
    const dot = 6.0; // cỡ một ô, để tia có nét pixel
    final paint = Paint()..isAntiAlias = false;
    final middle = inner.center.dx;
    canvas
      ..save()
      ..clipRect(inner, doAntiAlias: false);
    for (var y = 0.0; y < inner.height; y += dot) {
      paint.color = ray.withValues(alpha: 0.75 * (1 - y / inner.height));
      for (var x = dot / 2; x < inner.width / 2 + dot; x += dot) {
        // Chia góc nhìn từ trên đỉnh thành các múi, tô xen kẽ.
        if ((atan2(x, y + 24) / (pi / 18)).round().isOdd) continue;
        final top = inner.top + y;
        canvas
          ..drawRect(Rect.fromLTWH(middle + x - dot / 2, top, dot, dot), paint)
          ..drawRect(Rect.fromLTWH(middle - x - dot / 2, top, dot, dot), paint);
      }
    }
    canvas.restore();
    // Viền trong thứ hai.
    paint
      ..color = PixelColors.orange
      ..style = PaintingStyle.stroke
      ..strokeWidth = 3;
    canvas.drawRect(inner.deflate(1.5), paint);
  }
}

enum PixelIcon {
  next([
    '....#...',
    '....##..',
    '#######.',
    '########',
    '#######.',
    '....##..',
    '....#...',
  ]),
  back([
    '...#....',
    '..##....',
    '.#######',
    '########',
    '.#######',
    '..##....',
    '...#....',
  ]),
  done([
    '.......#',
    '......##',
    '.....##.',
    '#...##..',
    '##.##...',
    '.###....',
    '..#.....',
  ]),
  close([
    '##...##',
    '.##.##.',
    '..###..',
    '..###..',
    '..###..',
    '.##.##.',
    '##...##',
  ]);

  const PixelIcon(this.rows);

  final List<String> rows;

  int get columns => rows.first.length;

  void _paint(Canvas canvas, Offset origin, double dot, Color color) {
    final paint = Paint()
      ..isAntiAlias = false
      ..color = color;
    for (final (y, row) in rows.indexed) {
      for (var x = 0; x < columns; x++) {
        if (row[x] == '#') {
          canvas.drawRect(
            origin + Offset(x * dot, y * dot) & Size.square(dot),
            paint,
          );
        }
      }
    }
  }
}

/// Một [PixelIcon] đứng riêng, không bấm được.
class PixelIconView extends StatelessWidget {
  const PixelIconView(this.icon, {required this.color, super.key});

  static const double _dot = 2;

  final PixelIcon icon;
  final Color color;

  @override
  Widget build(BuildContext context) => CustomPaint(
    size: Size(icon.columns * _dot, icon.rows.length * _dot),
    painter: _IconPainter(icon, color),
  );
}

class _IconPainter extends CustomPainter {
  const _IconPainter(this.icon, this.color);

  final PixelIcon icon;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) =>
      icon._paint(canvas, Offset.zero, PixelIconView._dot, color);

  @override
  bool shouldRepaint(_IconPainter old) =>
      old.icon != icon || old.color != color;
}

class PixelButton extends StatelessWidget {
  const PixelButton({
    required this.icon,
    required this.label,
    required this.onPressed,
    this.color = PixelColors.blue,
    this.width = 48,
    super.key,
  });

  static const double height = 48;

  final PixelIcon icon;

  /// Cho trình đọc màn hình.
  final String label;

  /// `null` thì nút mờ đi và không bấm được.
  final VoidCallback? onPressed;
  final Color color;
  final double width;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      button: true,
      enabled: onPressed != null,
      label: label,
      onTap: onPressed,
      excludeSemantics: true,
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTap: onPressed,
        child: Opacity(
          opacity: onPressed == null ? 0.35 : 1,
          child: CustomPaint(
            size: Size(width, height),
            painter: _ButtonPainter(icon, color),
          ),
        ),
      ),
    );
  }
}

class _ButtonPainter extends CustomPainter {
  const _ButtonPainter(this.icon, this.color);

  final PixelIcon icon;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()..isAntiAlias = false;
    void fill(Rect rect, Color color) =>
        canvas.drawRect(rect, paint..color = color);

    final face = (Offset.zero & size).deflate(3);
    fill(Offset.zero & size, PixelColors.ink);
    fill(face, color);
    const edge = 4.0;
    fill(
      Rect.fromLTWH(face.left, face.top, face.width, edge),
      Color.lerp(color, const Color(0xFFFFFFFF), 0.35)!,
    );
    fill(
      Rect.fromLTWH(face.left, face.bottom - edge, face.width, edge),
      Color.lerp(color, PixelColors.ink, 0.35)!,
    );

    const dot = 3.0;
    final origin = Offset(
      ((size.width - icon.columns * dot) / 2).roundToDouble(),
      ((size.height - icon.rows.length * dot) / 2).roundToDouble(),
    );
    icon._paint(canvas, origin, dot, PixelColors.text);
  }

  @override
  bool shouldRepaint(_ButtonPainter old) =>
      old.icon != icon || old.color != color;
}
