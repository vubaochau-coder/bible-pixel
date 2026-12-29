enum Testament { oldTestament, newTestament }

final class Catalog {
  const Catalog(this.stories);

  /// Theo thứ tự hiển thị.
  final List<StorySummary> stories;

  List<StorySummary> of(Testament testament) => [
    for (final story in stories)
      if (story.testament == testament) story,
  ];
}

final class StorySummary {
  const StorySummary({
    required this.id,
    required this.title,
    required this.reference,
    required this.pageCount,
    required this.testament,
    required this.cover,
  });

  /// Không đổi sau khi phát hành: tiến độ đọc được lưu theo id.
  final String id;
  final String title;

  /// Đoạn Kinh Thánh, vd "Xuất Hành 3,1-12".
  final String reference;
  final int pageCount;
  final Testament testament;

  /// Tên file (không đuôi) trong `assets/art/covers/`.
  final String cover;
}
