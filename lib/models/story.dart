import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/models/scene.dart';

final class Story {
  const Story({
    required this.id,
    required this.title,
    required this.reference,
    required this.pages,
  });

  final String id;
  final String title;

  /// Đoạn Kinh Thánh, vd "Xuất Hành 3,1-12".
  final String reference;
  final List<StoryPage> pages;
}

final class StoryPage {
  const StoryPage({
    required this.verse,
    required this.scene,
    required this.text,
  });

  /// Câu gốc để đối chiếu, vd "Xh 3,2".
  final String verse;
  final Scene scene;
  final PageText text;
}
