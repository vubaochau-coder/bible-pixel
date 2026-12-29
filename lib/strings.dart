/// Mọi chữ trên giao diện (không gồm nội dung truyện).
abstract final class Strings {
  static const appName = 'Bible Pixel';
  static const oldTestament = 'Cựu Ước';
  static const newTestament = 'Tân Ước';
  static const noStories = 'Chưa có truyện nào.';
  static const loadFailed = 'Không mở được danh sách truyện.';
  static const finished = 'Đã đọc';

  static const divineSpeaker = 'Thiên Chúa';
  static const storyLoadFailed = 'Không mở được truyện này.';
  static const nextPage = 'Trang sau';
  static const previousPage = 'Trang trước';
  static const finishStory = 'Đọc xong';
  static const closeStory = 'Đóng truyện';
  static String pageOf(int page, int total) => 'Trang $page trên $total';
}
