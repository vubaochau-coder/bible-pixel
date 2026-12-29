# Bible Pixel

Đọc `KIM_CHI_NAM.md` trước khi làm bất cứ việc gì. Đó là nguồn quyết định duy nhất về sản phẩm, phong cách, kiến trúc và quy tắc; file này không lặp lại chúng.

- Muốn làm khác kim chỉ nam: hỏi chủ dự án, rồi sửa kim chỉ nam (tăng phiên bản, thêm dòng nhật ký) trong cùng PR.
- Thêm truyện: làm theo mẫu `assets/stories/burning_bush.json` và `tool/art/burning_bush.py`. Không sửa `lib/`.
- Lời kể phải được chủ dự án đọc duyệt. Nêu rõ chỗ nào đã rút gọn hoặc bỏ bớt so với câu gốc.
- Trả lời chủ dự án bằng tiếng Việt.

## Lệnh

Dùng đúng phiên bản Flutter ghi trong `.github/workflows/ci.yml`.

```bash
dart format lib test && flutter analyze && flutter test   # trước mỗi lần đẩy code
flutter build apk --release --target-platform android-arm64   # bản cài thử
python3 tool/art/burning_bush.py   # vẽ lại tranh, chạy từ thư mục gốc, cần numpy và pillow
python3 tool/art/home.py   # vẽ lại tranh trang chủ và icon app
```

Build APK cần Android SDK và mạng tới `dl.google.com`.
