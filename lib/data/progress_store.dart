import 'package:shared_preferences/shared_preferences.dart';

/// Tiến độ đọc, chỉ lưu trên máy.
final class ProgressStore {
  const ProgressStore(this._preferences);

  static Future<ProgressStore> open() async => ProgressStore(
    await SharedPreferencesWithCache.create(
      cacheOptions: const SharedPreferencesWithCacheOptions(),
    ),
  );

  static const _finishedKey = 'finished';

  final SharedPreferencesWithCache _preferences;

  static String _pageKey(String storyId) => 'page.$storyId';

  /// Trang đang đọc dở, tính từ 0.
  int pageOf(String storyId) => _preferences.getInt(_pageKey(storyId)) ?? 0;

  Future<void> savePage(String storyId, int page) =>
      _preferences.setInt(_pageKey(storyId), page);

  bool isFinished(String storyId) => _finished.contains(storyId);

  /// Đánh dấu đã đọc; lần sau mở lại từ trang đầu.
  Future<void> markFinished(String storyId) async {
    if (!isFinished(storyId)) {
      await _preferences.setStringList(_finishedKey, [..._finished, storyId]);
    }
    await _preferences.remove(_pageKey(storyId));
  }

  List<String> get _finished =>
      _preferences.getStringList(_finishedKey) ?? const [];
}
