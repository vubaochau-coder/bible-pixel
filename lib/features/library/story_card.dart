import 'dart:math';

import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/strings.dart';
import 'package:material_ui/material_ui.dart';

/// Thẻ của một truyện trong danh sách. Chạm chỗ nào cũng mở truyện.
class StoryCard extends StatelessWidget {
  const StoryCard({
    required this.story,
    required this.page,
    required this.finished,
    required this.onTap,
    super.key,
  });

  static const _small = TextStyle(color: PixelColors.brown, fontSize: 14);

  static const _finishedStyle = TextStyle(
    color: PixelColors.green,
    fontSize: 14,
    fontWeight: FontWeight.bold,
  );

  final StorySummary story;

  /// Trang đang đọc dở, tính từ 0; bằng 0 thì không hiện tiến độ.
  final int page;
  final bool finished;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return MergeSemantics(
      child: Semantics(
        button: true,
        child: GestureDetector(
          behavior: HitTestBehavior.opaque,
          onTap: onTap,
          child: PixelPanel(
            color: PixelColors.paper,
            child: Row(
              children: [
                _Cover(story.cover),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        story.title,
                        style: const TextStyle(
                          color: PixelColors.lightText,
                          fontSize: 20,
                          height: 1.25,
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      const SizedBox(height: 2),
                      Text(story.reference, style: _small),
                      if (page > 0) ..._progress(),
                      if (finished) ..._finished(),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  List<Widget> _progress() {
    // Bản cập nhật có thể làm truyện ngắn lại.
    final current = min(page + 1, story.pageCount);
    return [
      const SizedBox(height: 8),
      Container(
        height: 8,
        color: PixelColors.track,
        alignment: Alignment.centerLeft,
        child: FractionallySizedBox(
          widthFactor: current / story.pageCount,
          child: Container(color: PixelColors.orange),
        ),
      ),
      const SizedBox(height: 4),
      Text(
        Strings.pageOf(current, story.pageCount),
        style: _small.copyWith(color: PixelColors.lightText),
      ),
    ];
  }

  List<Widget> _finished() => const [
    SizedBox(height: 6),
    Row(
      children: [
        Icon(Icons.check_circle_rounded, color: PixelColors.green, size: 24),
        SizedBox(width: 8),
        Flexible(child: Text(Strings.finished, style: _finishedStyle)),
      ],
    ),
  ];
}

class _Cover extends StatelessWidget {
  const _Cover(this.name);

  static const _artSize = 48;
  static const _targetSize = 96;

  final String name;

  @override
  Widget build(BuildContext context) {
    // Phóng theo số nguyên pixel của màn hình để mọi ô to bằng nhau.
    final ratio = MediaQuery.devicePixelRatioOf(context);
    final factor = max(1, (_targetSize * ratio / _artSize).round());
    final size = _artSize * factor / ratio;
    return Image.asset(
      'assets/art/covers/$name.png',
      width: size,
      height: size,
      fit: BoxFit.fill,
      filterQuality: FilterQuality.none,
      excludeFromSemantics: true,
    );
  }
}
