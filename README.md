# Bible Pixel

Sách truyện Kinh Thánh bằng pixel art cho trẻ em, viết bằng Flutter.

- **[KIM_CHI_NAM.md](KIM_CHI_NAM.md)**: mọi quyết định, kiến trúc và quy tắc của dự án. Đọc file này trước khi sửa bất cứ thứ gì.
- `docs/prototype/`: các bản vẽ thử và script tạo ra chúng. Chỉ để tham khảo, không phải tài nguyên của app.

Trạng thái: đã có khung dự án (model, đọc nội dung, test, CI). Chưa có truyện và màn đọc.

## Chạy

Cần Flutter 3.50.4.

```bash
flutter run
```

Kiểm tra trước khi đẩy code:

```bash
dart format lib test && flutter analyze && flutter test
```

![Màn hình đọc thử](docs/prototype/man_hinh_doc.gif)
