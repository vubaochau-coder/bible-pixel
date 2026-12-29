import 'dart:math';

import 'package:flutter/widgets.dart';

abstract final class PixelColors {
  static const ink = Color(0xFF1A1024);
  static const navy = Color(0xFF18213F);
  static const sky = Color(0xFF5189B0);
  static const paper = Color(0xFFFBF1DC);
  static const track = Color(0xFFE6D9BE);
  static const green = Color(0xFF2E7D4F);
  static const gold = Color(0xFFC98A3C);
  static const goldLight = Color(0xFFF0C26A);
  static const text = Color(0xFFFBF1DC);
  static const light = Color(0xFFFFF1C9);
  static const lightText = Color(0xFF4A2A12);
  static const brown = Color(0xFF9A4A12);
  static const red = Color(0xFF9C3A34);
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

/// Tranh pixel vuông, tĩnh, phóng theo số nguyên pixel của màn hình cho gần
/// [targetSize] nhất.
class PixelImage extends StatelessWidget {
  const PixelImage(
    this.path, {
    required this.artSize,
    required this.targetSize,
    super.key,
  });

  /// Tính từ `assets/art/`.
  final String path;
  final int artSize;
  final double targetSize;

  @override
  Widget build(BuildContext context) {
    final ratio = MediaQuery.devicePixelRatioOf(context);
    final factor = max(1, (targetSize * ratio / artSize).round());
    final size = artSize * factor / ratio;
    return Image.asset(
      'assets/art/$path',
      width: size,
      height: size,
      fit: BoxFit.fill,
      filterQuality: FilterQuality.none,
      excludeFromSemantics: true,
    );
  }
}

/// Nút to có khung vàng chạm trổ và huy hiệu ở cạnh trên, rộng theo chỗ được
/// giao.
class PixelBannerButton extends StatelessWidget {
  const PixelBannerButton({
    required this.label,
    required this.badge,
    required this.color,
    required this.onPressed,
    super.key,
  });

  static const double _badgeSize = 48;

  final String label;

  /// Huy hiệu 24 × 24, đường dẫn tính từ `assets/art/`.
  final String badge;
  final Color color;
  final VoidCallback onPressed;

  @override
  Widget build(BuildContext context) {
    return MergeSemantics(
      child: Semantics(
        button: true,
        child: GestureDetector(
          behavior: HitTestBehavior.opaque,
          onTap: onPressed,
          child: Stack(
            alignment: Alignment.topCenter,
            children: [
              Padding(
                padding: const EdgeInsets.only(top: _badgeSize / 2),
                child: CustomPaint(
                  painter: _BannerPainter(color),
                  child: Container(
                    width: double.infinity,
                    padding: const EdgeInsets.fromLTRB(16, 24, 16, 14),
                    child: Text(
                      label,
                      textAlign: TextAlign.center,
                      style: const TextStyle(
                        color: PixelColors.light,
                        fontSize: 22,
                        height: 1.3,
                        fontWeight: FontWeight.bold,
                        shadows: [
                          Shadow(color: PixelColors.ink, offset: Offset(0, 2)),
                        ],
                      ),
                    ),
                  ),
                ),
              ),
              PixelImage(badge, artSize: 24, targetSize: _badgeSize),
            ],
          ),
        ),
      ),
    );
  }
}

class _BannerPainter extends CustomPainter {
  const _BannerPainter(this.color);

  static const _dot = 2.0;
  static const _goldDark = Color(0xFF8A5A24);

  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()..isAntiAlias = false;
    void fill(Rect rect, Color color) =>
        canvas.drawRect(rect, paint..color = color);

    /// Hình chữ nhật có bốn góc cắt bậc thang.
    void stepped(Rect rect, Color color) {
      for (var i = 0; i <= 3; i++) {
        fill(
          Rect.fromLTRB(
            rect.left + (3 - i) * _dot,
            rect.top + i * _dot,
            rect.right - (3 - i) * _dot,
            rect.bottom - i * _dot,
          ),
          color,
        );
      }
    }

    /// Viên ngọc hình thoi.
    void gem(Offset center, int radius, Color color) {
      for (var y = -radius; y <= radius; y++) {
        final half = radius - y.abs();
        fill(
          Rect.fromLTWH(
            center.dx - (half + 0.5) * _dot,
            center.dy + (y - 0.5) * _dot,
            (half * 2 + 1) * _dot,
            _dot,
          ),
          color,
        );
      }
    }

    final outer = Offset.zero & size;
    stepped(outer, PixelColors.ink);
    // Khung vàng: sáng ở trên, tối ở dưới.
    final frame = outer.deflate(_dot);
    stepped(frame, _goldDark);
    stepped(
      Rect.fromLTRB(frame.left, frame.top, frame.right, frame.bottom - _dot),
      PixelColors.goldLight,
    );
    stepped(
      Rect.fromLTRB(
        frame.left,
        frame.top + _dot,
        frame.right,
        frame.bottom - _dot,
      ),
      PixelColors.gold,
    );
    stepped(outer.deflate(_dot * 3), PixelColors.ink);
    final face = outer.deflate(_dot * 4);
    stepped(face, color);

    // Họa tiết nền: lưới hình thoi chìm, cân từ giữa ra.
    canvas
      ..save()
      ..clipRect(face.deflate(_dot * 2), doAntiAlias: false);
    final pattern = Color.lerp(color, const Color(0xFFFFFFFF), 0.14)!;
    const step = _dot * 6;
    final columns = (face.width / step / 2).ceil();
    final rows = (face.height / step / 2).ceil();
    for (var y = -rows; y <= rows; y++) {
      for (var x = -columns; x <= columns; x++) {
        if ((x + y).isOdd) continue;
        final at = face.center + Offset(x * step, y * step);
        gem(at, 2, pattern);
        gem(at, 0, color);
      }
    }
    canvas.restore();

    // Đường chỉ vàng chấm bi ở cạnh trong.
    final stitch = face.deflate(_dot * 2);
    for (var x = _dot * 3; x < stitch.width / 2; x += _dot * 3) {
      for (final dx in [stitch.center.dx - x, stitch.center.dx + x - _dot]) {
        for (final dy in [stitch.top, stitch.bottom - _dot]) {
          fill(Offset(dx, dy) & const Size.square(_dot), PixelColors.gold);
        }
      }
    }

    // Ngọc ở giữa hai cạnh bên và giữa cạnh dưới.
    for (final at in [
      Offset(_dot * 3.5, size.height / 2),
      Offset(size.width - _dot * 3.5, size.height / 2),
      Offset(size.width / 2, size.height - _dot * 3.5),
    ]) {
      gem(at, 4, PixelColors.ink);
      gem(at, 3, PixelColors.gold);
      gem(at, 1, PixelColors.light);
    }
  }

  @override
  bool shouldRepaint(_BannerPainter old) => old.color != color;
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
    final columns = icon.rows.first.length;
    final origin = Offset(
      ((size.width - columns * dot) / 2).roundToDouble(),
      ((size.height - icon.rows.length * dot) / 2).roundToDouble(),
    );
    for (final (y, row) in icon.rows.indexed) {
      for (var x = 0; x < columns; x++) {
        if (row[x] == '#') {
          fill(
            origin + Offset(x * dot, y * dot) & const Size.square(dot),
            PixelColors.text,
          );
        }
      }
    }
  }

  @override
  bool shouldRepaint(_ButtonPainter old) =>
      old.icon != icon || old.color != color;
}
