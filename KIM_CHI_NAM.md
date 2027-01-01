# Kim chỉ nam dự án

**Phiên bản:** 1.20.0 · **Ngày:** 2027-01-02 · **Trạng thái:** đã duyệt

File này là nguồn quyết định duy nhất của dự án. Code và tài liệu khác mâu thuẫn với nó thì file này đúng, hoặc phải sửa file này trước.

- `[CHỐT]`: chủ dự án đã quyết định.
- `[ĐỀ XUẤT]`: chưa được duyệt; được duyệt thì đổi thành `[CHỐT]`.
- Cách sửa file: xem [mục 11](#11-cách-sửa-file-này). Lịch sử: xem [mục 12](#12-nhật-ký-quyết-định).

---

## 1. Sản phẩm

Sách truyện Kinh Thánh bằng pixel art trên điện thoại: từ trang chủ chọn Cựu Ước hoặc Tân Ước, chọn một câu chuyện, đọc từng trang có hình và chữ, bấm để qua trang.

| Mục | Quyết định | |
|---|---|---|
| Nền tảng | App Android, phát hành trên Google Play | `[CHỐT]` |
| Công nghệ | Flutter | `[CHỐT]` |
| Application ID | `com.chauvb.biblepixel` (tên package Dart: `biblepixel`) | `[CHỐT]` |
| Người đọc | Trẻ em | `[CHỐT]` |
| Độ tuổi | Khoảng 6–10, đã biết đọc | `[CHỐT]` |
| Giọng đọc | Không có | `[CHỐT]` |
| Ngôn ngữ | Tiếng Việt trước | `[CHỐT]` |
| Mạng | Offline hoàn toàn, không tài khoản, không thu thập dữ liệu | `[CHỐT]` |
| Tiền | Bản 1 miễn phí, không quảng cáo, không thanh toán. Xét lại sau khi có người dùng | `[CHỐT]` |

**Không làm trong bản 1:** gameplay RPG, đố vui, tài khoản, giọng đọc, quảng cáo, thông báo đẩy, đồng bộ đám mây.

## 2. Hình ảnh

### Phong cách
| Loại cảnh | Phong cách | |
|---|---|---|
| Mặc định | **Chibi** nhìn từ trên kiểu RPG, mặt đơn giản, có cử động nhỏ | `[CHỐT]` |
| Truyện hoặc trang cần trang nghiêm | **Toàn cảnh** 16-bit nhiều ánh sáng; dùng cho vài trang hoặc cả truyện | `[CHỐT]` |
| Khung hội thoại | Có **avatar chi tiết**, là ảnh tĩnh | `[CHỐT]` |
| Người đang nói | Trong cảnh chibi có mũi tên trắng nhấp nhô trên đầu người đang nói | `[CHỐT]` |
| Lời Thiên Chúa | Không avatar, không vẽ hình người. Khung chữ sáng có tia sáng, viền kép và tên "Thiên Chúa"; trên tranh có ánh sáng từ trên chiếu xuống | `[CHỐT]` |
| Ngày và đêm | Mọi tranh trong một truyện cùng thời điểm trong ngày, trừ khi câu chuyện chuyển sang lúc khác | `[CHỐT]` |
| Nền app và menu | Nền xanh biển vừa `#5189B0`, chữ trên nền màu kem; thẻ màu giấy, chữ nâu. Dấu "Đã đọc" là biểu tượng nét mịn màu xanh lá, không phải pixel | `[CHỐT]` |
| Thương Khó, Đóng Đinh | Cả truyện dùng Toàn cảnh, ít cử động | `[CHỐT]` |

### Kích thước chuẩn `[CHỐT]`
Đơn vị là pixel của tranh gốc. App tự phóng to; không lưu ảnh đã phóng.

| Tài nguyên | Kích thước | Ghi chú |
|---|---|---|
| Nền chibi | 90 × 120 | Nội dung quan trọng nằm trong vùng an toàn 78 × 96 ở giữa |
| Tranh toàn cảnh | 180 × 240 | Cùng tỉ lệ 3:4, vùng an toàn 156 × 192 |
| Khung hình nhân vật | 24 × 24 | Điểm neo: giữa hai bàn chân |
| Khung hình con vật, đồ vật | Bội số của 8 | Điểm neo: giữa cạnh dưới |
| Avatar | 48 × 48 | 1 khung hình, không cử động |
| Bìa truyện | 48 × 48 | Hiện trong danh sách, phóng gần 96 dp nhất theo số nguyên |
| Tranh trang chủ | 90 × 200 | Cỡ pixel như cảnh chibi. Vùng an toàn 78 × 140 ở giữa |
| Huy hiệu trên nút | 24 × 24 | 1 khung hình, viền vàng tròn |
| Icon app | 54 × 54 | Ứng với 108 dp của icon thích ứng. Hình chính nằm trong hình tròn 33 ô ở giữa |

- Phóng theo **số nguyên**, `FilterQuality.none`. Bề ngang dư thì cắt đều hai bên, vì vậy mới có vùng an toàn.
- Cử động: 2–8 khung hình, 6 khung hình/giây, lặp liền mạch.
- Nhân vật chibi đứng yên chỉ gật đầu 1 pixel, thân và chân không nhún theo.
- Trên cùng một trang chibi, mọi thứ trong cảnh dùng chung một cỡ pixel.
- Máy bật "giảm chuyển động" thì cảnh đứng yên ở khung hình đầu.
- Một nhân vật giữ nguyên màu áo và dáng ở mọi truyện để trẻ nhận ra.
- Chúa Giê-su, bà Ma-ri-a và ông Giu-se luôn có vòng thánh: một vành vàng tròn, rỗng ở giữa, nằm sau đầu, cân theo chiều ngang và tâm hơi cao hơn giữa đầu. Thiên thần có vầng sáng dẹt trên đầu. Các nhân vật khác không có. `[CHỐT]`

## 3. Nội dung

1. Lời kể **tự viết**, không chép và không sửa nhẹ từ bản dịch hay sách khác. `[CHỐT]`
2. Bám sát đoạn Kinh Thánh; **kể lại, không giảng giải**. `[CHỐT]`
3. Câu thoại được phép phóng tác cho trẻ dễ hiểu, nhưng không thêm sự kiện. Riêng **lời Thiên Chúa và Chúa Giê-su** phải bám sát ý câu gốc. `[CHỐT]`
4. Mỗi truyện ghi nguồn (sách, chương, câu); mỗi trang ghi câu gốc trong dữ liệu để đối chiếu. `[CHỐT]`
5. Mỗi trang **tối đa 25 từ**; mỗi truyện ít nhất 5 trang, không giới hạn tối đa. `[CHỐT]`
6. Chỉ chọn truyện mà Công giáo và Tin Lành đều có. `[CHỐT]`
7. Cảnh bạo lực được kể nhẹ đi, không tả chi tiết, nhưng không đổi nội dung. `[CHỐT]`
8. Tên riêng và tên sách viết theo cách gọi **Công giáo**: Mô-sê, Khô-rếp, Xuất Hành. `[CHỐT]`
9. Hình, font, âm thanh phải tự làm hoặc có giấy phép **cho phép dùng thương mại**; ghi nguồn vào `assets/CREDITS.md`. `[CHỐT]`

## 4. Công nghệ `[CHỐT]`

| Việc | Chọn | Lý do |
|---|---|---|
| Flutter | 3.50.x stable (Dart 3.14) | Bản stable tại ngày viết; ghim phiên bản chính xác trong CI |
| Giao diện | `material_ui` | Từ Flutter 3.50 mẫu dự án chính thức dùng package này cho Material |
| Vẽ cảnh | `CustomPainter` + `Ticker` có sẵn | Chỉ có cử động lặp. Không cần game engine |
| Trạng thái | `ChangeNotifier` + `ListenableBuilder` có sẵn | Trạng thái chỉ gồm trang hiện tại và truyện đã đọc |
| Điều hướng | `Navigator` có sẵn | Bản 1 chỉ có 2 màn hình |
| Lưu tiến độ | `shared_preferences` | Chỉ lưu vài giá trị nhỏ |
| Nội dung | JSON trong `assets/` | Thêm truyện không phải sửa code |
| Font | Be Vietnam Pro (giấy phép OFL), đóng gói trong app | Đủ dấu tiếng Việt, chạy offline |
| Kiểm tra code | `flutter_lints`, `dart format`, GitHub Actions | |
| Vẽ tài nguyên | Script Python trong `tool/art/`; có thể chỉnh tay bằng Aseprite | App chỉ dùng file PNG kết quả |

**Không dùng trong bản 1:** Flame, Riverpod, Bloc, go_router, sinh code JSON, Firebase. Chúng tốt, nhưng app chưa có bài toán cần đến.
Muốn thêm một package: ghi vào nhật ký lý do, và vì sao công cụ có sẵn không đủ.
**Khi nào xét lại Flame:** khi trẻ điều khiển được nhân vật, hoặc cần va chạm, camera.

## 5. Kiến trúc `[CHỐT]`

```
┌───────────────────────────────┐
│ features/ home,library,reader │  màn hình + controller
└───────┬───────────────┬───────┘
        ▼               ▼
┌──────────────┐ ┌──────────────┐
│ pixel/       │ │ data/        │  vẽ cảnh │ đọc JSON, lưu tiến độ
└───────┬──────┘ └──────┬───────┘
        ▼               ▼
┌───────────────────────────────┐
│ models/                       │  Dart thuần, không import Flutter
└───────────────────────────────┘
```

**Luật phụ thuộc:** chỉ được import theo chiều mũi tên.
- `models/` không import gì trong dự án, không import Flutter.
- `pixel/` và `data/` không biết nhau.
- Các thư mục trong `features/` không import lẫn nhau; phần dùng chung đưa xuống `pixel/`.
- Không nơi nào trong code được nhắc tên một câu chuyện hay nhân vật cụ thể.

```
lib/
  main.dart               khởi tạo và nối các phần
  app.dart                theme, điều hướng
  strings.dart            mọi chữ trên giao diện
  models/                 story, scene, page_text, sprite, character
  data/                   json_node, story_repository, progress_store
  pixel/                  pixel_scale, sprite_cache, scene_view, pixel_widgets, future_view
  features/home/          trang chủ
  features/library/       danh sách truyện
  features/reader/        màn đọc
assets/
  catalog.json            thứ tự và nhóm truyện
  characters.json         tên, avatar của nhân vật
  sprites.json            mô tả mọi sprite sheet
  stories/<id>.json       một file cho mỗi truyện
  art/avatars|backgrounds|characters|covers|home|panoramas|props/
  CREDITS.md
tool/art/                 script vẽ
test/
```

## 6. Class core `[CHỐT]`

### models/: dữ liệu bất biến
| Class | Vai trò |
|---|---|
| `Catalog`, `StorySummary` | Danh sách truyện: id, tên, nguồn, số trang, giao ước (Cựu/Tân Ước), ảnh bìa |
| `Story` | Một truyện: thông tin, nguồn Kinh Thánh, danh sách `StoryPage` |
| `StoryPage` | Một trang = **một `Scene` + một `PageText`** |
| `Scene` *(sealed)* | `ChibiScene` (nền + các `Actor`) hoặc `PanoramaScene` (một tranh toàn cảnh) |
| `Actor` | Sprite nào, clip nào, đứng ở đâu, có lật ngang không, là nhân vật nào (nếu có) |
| `PageText` *(sealed)* | `Narration`, `Dialogue` (có người nói) hoặc `DivineSpeech` |
| `Character` | Tên hiển thị và avatar của người nói. Sprite do `Actor` chỉ định |
| `SpriteSheet`, `SpriteClip` | File ảnh, cỡ khung hình; các khung hình của từng cử động |

```dart
final class StoryPage {
  const StoryPage({required this.scene, required this.text, required this.verse});
  final Scene scene;
  final PageText text;
  final String verse; // câu gốc để đối chiếu, vd "Xh 3,2"
}

sealed class Scene { const Scene(); }
final class ChibiScene extends Scene { /* background, actors */ }
final class PanoramaScene extends Scene { /* sprite, clip */ }

sealed class PageText { const PageText(this.body); final String body; }
final class Narration extends PageText { /* title? */ }
final class Dialogue extends PageText { /* characterId */ }
final class DivineSpeech extends PageText { /* không có người nói */ }
```

Dùng `sealed` để khi thêm một loại mới, trình biên dịch chỉ ra mọi chỗ `switch` cần xử lý. Không viết nhánh `default` cho các `switch` này.

### data/
| Class | Vai trò |
|---|---|
| `StoryRepository` | Đọc JSON từ `AssetBundle`, trả về model. Nơi **duy nhất** biết định dạng JSON |
| `JsonNode`, `ContentException` | Đọc JSON có kiểm tra kiểu; lỗi nêu rõ file và trường sai |
| `ProgressStore` | Truyện đã đọc xong, trang đang đọc dở |

### pixel/
| Class | Vai trò |
|---|---|
| `PixelScale` | Tính hệ số phóng số nguyên và phần cắt. Hàm thuần, bắt buộc có test |
| `SpriteCache` | Nạp, giữ và giải phóng `ui.Image` |
| `SceneView` | Widget nhận một `Scene`, giữ **một** `Ticker` duy nhất cho cả cảnh |
| `ScenePainter` | Vẽ nền, rồi các actor theo thứ tự `y` tăng dần |
| `PixelPanel`, `PixelButton`, `PixelBannerButton`, `PixelImage`, `PixelColors` | Khung vàng, nút bấm, bảng màu |
| `FutureView` | Chờ nạp dữ liệu; lỗi được báo lên `FlutterError`, người đọc thấy một câu ngắn |

### features/
| Class | Vai trò |
|---|---|
| `HomeScreen` | Tên app trên tranh toàn màn hình (sprite `home`) và hai nút Cựu Ước, Tân Ước, qua callback `onOpenTestament`. Tranh hỏng thì nút vẫn dùng được |
| `LibraryScreen` | Danh sách truyện của một phần (Cựu Ước hoặc Tân Ước); phần chưa có truyện thì báo sắp có. Mở truyện qua callback `onOpenStory`; `app.dart` nối với màn đọc |
| `StoryCard` | Thẻ khung vàng của một truyện: bìa, tên, nguồn, trang đang đọc dở, dấu đã đọc. Chạm chỗ nào cũng mở truyện |
| `ReaderScreen` | `SceneView` ở trên, `PageTextBox` ở dưới |
| `ReaderController` | Trang hiện tại, tới, lui, báo đọc xong. Không chứa widget |
| `PageTextBox` | `switch` theo `PageText` để chọn kiểu khung |
| `PageDots` | Dãy ô chỉ trang, luôn một hàng; truyện dài thì ô thu nhỏ lại |

## 7. Định dạng truyện `[CHỐT]`

```json
{
  "schemaVersion": 2,
  "id": "burning_bush",
  "title": "Bụi gai bốc cháy",
  "reference": "Xuất Hành 3,1-12",
  "pages": [
    {
      "verse": "Xh 3,1-2",
      "scene": {
        "type": "chibi",
        "background": "desert_cliff",
        "actors": [
          { "sprite": "burning_bush", "clip": "burn", "x": 62, "y": 66 },
          { "sprite": "moses", "clip": "idle", "x": 36, "y": 72, "character": "moses" },
          { "sprite": "sheep", "clip": "graze", "x": 14, "y": 66, "flip": false }
        ]
      },
      "text": { "type": "narration", "body": "Một ngày nọ, Mô-sê dẫn đàn chiên đến núi Khô-rếp. Bỗng ông thấy một bụi gai đang cháy rực." }
    },
    {
      "verse": "Xh 3,3",
      "scene": { "type": "panorama", "sprite": "burning_bush_day", "clip": "loop" },
      "text": { "type": "dialogue", "character": "moses", "body": "Lạ quá! Lửa cháy to mà cây không bị thiêu!" }
    }
  ]
}
```

Ba file dùng chung:

```json
// catalog.json: "testament" là "old" hoặc "new"; "title", "reference", "pageCount" phải khớp với file truyện
{ "schemaVersion": 2, "stories": [
  { "id": "burning_bush", "title": "Bụi gai bốc cháy", "reference": "Xuất Hành 3,1-12", "pageCount": 10,
    "testament": "old", "cover": "burning_bush" }
] }

// characters.json
{ "schemaVersion": 2, "characters": {
  "moses": { "name": "Mô-sê", "avatar": "moses" }
} }

// sprites.json: khung hình xếp một hàng ngang, đánh số từ 0
{ "schemaVersion": 2, "sprites": {
  "moses": { "image": "characters/moses.png", "frameWidth": 24, "frameHeight": 24, "clips": { "idle": [0, 1] } }
} }
```

(File thật không được có chú thích `//`.)

- `text.type` là `narration` (có thể thêm `title`), `dialogue` hoặc `divine`.
- Ảnh nền, bìa, avatar được gọi bằng tên file không đuôi; riêng `image` của sprite là đường dẫn từ `assets/art/`.
- Trường lạ bị coi là lỗi, để không bỏ sót chỗ gõ sai.
- `id` viết `snake_case` tiếng Anh, **không bao giờ đổi** sau khi phát hành vì tiến độ đọc được lưu theo nó.
- `character` của actor là id trong `characters.json`, chỉ ghi cho người, thiên thần, hoặc con vật biết nói trong câu chuyện. Trang chibi có `dialogue` thì người nói phải gắn với đúng một actor, để mũi tên chỉ đúng.
- `x`, `y` là vị trí điểm neo trên lưới 90 × 120.
- Đổi định dạng theo cách làm hỏng file cũ: tăng `schemaVersion` và chuyển mọi file trong cùng một PR. App chỉ cần đọc phiên bản mới nhất, vì dữ liệu luôn đi kèm app.

## 8. Quy tắc mở rộng `[CHỐT]`

| Muốn thêm | Chỉ được động vào | Không được động vào |
|---|---|---|
| Truyện | `stories/<id>.json`, `catalog.json`, ảnh mới nếu cần | `lib/` |
| Nhân vật | `characters.json`, `sprites.json`, avatar và sprite | `lib/` |
| Cử động | Sprite sheet, `sprites.json` | `lib/` |
| Loại cảnh hoặc loại chữ | Class con `sealed` mới + chỗ đọc JSON + chỗ hiển thị + test | Các loại đã có |
| Màn hình | Một thư mục mới trong `features/` | Các feature khác |

1. **Thêm truyện mà phải sửa `lib/` là dấu hiệu kiến trúc sai.** Dừng lại, ghi vào nhật ký rồi mới sửa.
2. Tìm tài nguyên dùng lại được trước khi vẽ mới.
3. Chỉ tách phần dùng chung khi đã có **hai** nơi thật sự cần.
4. Không tạo interface khi chỉ có một cách cài đặt.

**Một truyện được coi là xong khi:** test nội dung qua · đã đối chiếu từng trang với câu gốc · chủ dự án đã đọc và xem trên máy thật · nguồn tài nguyên đã ghi.

## 9. Chuẩn code và kiểm thử `[CHỐT]`

- Tên file, class, biến: tiếng Anh. Nội dung truyện, tài liệu: tiếng Việt.
- Chữ trên giao diện gom vào một file `strings.dart`; không viết rải rác trong widget.
- Model bất biến; không dùng `dynamic` ngoài `StoryRepository`; không bỏ qua lỗi trong im lặng.
- Lỗi dữ liệu phải nêu rõ file, trang và trường sai.
- Nút bấm tối thiểu 48 dp; chữ theo cỡ chữ hệ thống, dài quá thì khung chữ cuộn được.

**Test bắt buộc**
1. **Test nội dung**, tự chạy qua *mọi* truyện: đọc được, id không trùng, mọi sprite, clip, nhân vật, ảnh đều tồn tại, actor nằm trong khung, có nguồn, khớp với catalog, tối đa 25 từ mỗi trang.
2. `PixelScale` với các bề ngang 720, 1080, 1220, 1440.
3. `ReaderController`: trang đầu, trang cuối, đọc xong, mở lại trang dở.
4. Widget test cho màn đọc với mỗi loại `PageText`.
5. **Test kiến trúc**: kiểm tra luật phụ thuộc ở mục 5.

**Git**
- `main` luôn chạy được. Làm trên nhánh `feat/…`, `fix/…`, `story/…`, `docs/…`; gộp qua PR khi CI xanh.
- Commit theo Conventional Commits: `feat:`, `fix:`, `story:`, `art:`, `docs:`, `test:`, `chore:`.
- CI chạy `dart format --set-exit-if-changed`, `flutter analyze`, `flutter test` và build thử APK.
- CI chạy cho PR vào `main` và cho `main`, chỉ khi có thay đổi ở code, tài nguyên, cấu hình build hoặc chính CI. PR chỉ sửa tài liệu không cần CI.
- Sau khi gộp, `main` không kiểm lại bộ file mà CI của PR đã kiểm; khác bộ file, hoặc đổi thứ quyết định cache, thì chạy đầy đủ.
- Repo là public: workflow chỉ có quyền đọc và không dùng `pull_request_target`.
- Không commit keystore, `key.properties` hay mật khẩu.

## 10. Phát hành

- Target API: tối thiểu **36 (Android 16)**; Play [bắt buộc với app mới từ 31/08/2026](https://support.google.com/googleplay/android-developer/answer/11926878).
- Khai báo trẻ em là đối tượng, theo [chính sách Families](https://support.google.com/googleplay/android-developer/answer/9893335); có trang chính sách quyền riêng tư và khai Data safety. Đọc lại bản chính sách mới nhất trước khi nộp.
- `[CHỐT]` Bản release không xin quyền `INTERNET`, không có SDK phân tích hay quảng cáo.
- `[CHỐT]` Thiết kế cho màn hình dọc. Máy tính bảng: giữ khung dọc ở giữa, hai bên là nền, vì Android 16 có thể bỏ qua khóa xoay trên màn hình lớn.
- `[CHỐT]` Phiên bản app theo `MAJOR.MINOR.PATCH+build`: thêm truyện tăng MINOR, sửa lỗi tăng PATCH.

### Câu hỏi còn mở
| # | Câu hỏi | Tạm dùng |
|---|---|---|
| Q1 | Tên app hiển thị? | Tên tạm "Bible Pixel"; đổi được sau, không phụ thuộc Application ID |
| Q4 | Màn danh sách: danh sách thường hay dòng thời gian? | Mỗi phần Cựu Ước, Tân Ước một danh sách |
| Q5 | 10 truyện đầu tiên là những truyện nào? | Bắt đầu với Bụi gai bốc cháy |

## 11. Cách sửa file này

1. Sửa nội dung, tăng **Phiên bản** ở đầu file:
   - MAJOR: đổi hướng sản phẩm hoặc thay kiến trúc.
   - MINOR: thêm hoặc đổi một quyết định, một quy tắc.
   - PATCH: sửa câu chữ, không đổi ý.
2. Thêm một dòng vào nhật ký: quyết định, lý do, ai quyết.
3. **Không xóa hay sửa dòng cũ.** Quyết định bị thay thì ghi dòng mới "thay cho D-xx".
4. Thay đổi về code và về quy tắc liên quan nằm trong cùng một PR.

## 12. Nhật ký quyết định

| Mã | Bản | Ngày | Quyết định | Lý do | Ai quyết |
|---|---|---|---|---|---|
| D-01 | 0.1.0 | 2026-12-28 | Sách truyện chọn từ danh sách, không phải game RPG | Đơn giản, đúng ý "từ điển truyện" | Chủ dự án |
| D-02 | 0.1.0 | 2026-12-28 | App mobile lên Google Play, viết bằng Flutter | Sở trường của chủ dự án; đã có tài khoản Play | Chủ dự án |
| D-03 | 0.1.0 | 2026-12-28 | Người đọc là trẻ em | Dễ tiếp cận, nhớ lâu | Chủ dự án |
| D-04 | 0.1.0 | 2026-12-28 | Phong cách chính là chibi có cử động nhỏ | Gần ý tưởng ban đầu; dùng lại được nhiều hình | Chủ dự án |
| D-05 | 0.1.0 | 2026-12-28 | Truyện trang nghiêm dùng phong cách toàn cảnh | Chibi có thể thiếu trang nghiêm | Chủ dự án |
| D-06 | 0.1.0 | 2026-12-28 | Khung thoại có avatar chi tiết, tĩnh | Bù cho mặt chibi đơn giản; giảm công vẽ | Chủ dự án |
| D-07 | 0.1.0 | 2026-12-28 | Bỏ giọng đọc | Không thu âm | Chủ dự án |
| D-08 | 0.1.0 | 2026-12-28 | Mọi thay đổi hướng dẫn phải có phiên bản và nhật ký | Theo dõi được quyết định | Chủ dự án |
| D-09 | 0.2.0 | 2026-12-28 | Application ID là `com.chauvb.biblepixel` (đóng Q2) | Ngắn, hợp lệ, không gắn với tên hiển thị. Không đổi được sau khi lên Play | Chủ dự án |
| D-10 | 0.3.0 | 2026-12-28 | Tên riêng viết theo cách gọi Công giáo (đóng Q3) | Cần một cách viết thống nhất cho mọi truyện | Chủ dự án |
| D-11 | 1.0.0 | 2026-12-28 | Duyệt toàn bộ mục `[ĐỀ XUẤT]` của bản 0.3.0 | Đủ để bắt đầu dựng app | Chủ dự án |
| D-12 | 1.1.0 | 2026-12-28 | Dùng package `material_ui` | Mẫu `flutter create` của 3.50 dùng package này thay cho Material trong SDK | Claude, khi dựng khung |
| D-13 | 1.1.0 | 2026-12-28 | Bỏ `sprite` khỏi `Character` | `Actor` đã chỉ định sprite; giữ cả hai sẽ có hai nguồn cho một thông tin | Claude, khi dựng khung |
| D-14 | 1.1.0 | 2026-12-28 | Chốt định dạng `catalog.json`, `characters.json`, `sprites.json`; trường lạ là lỗi | Kim chỉ nam trước đó chỉ mô tả file truyện | Claude, khi dựng khung |
| D-15 | 1.2.0 | 2026-12-29 | Bìa truyện 48 × 48 | Cùng cỡ avatar, đủ rõ trong danh sách | Claude, khi làm màn đọc |
| D-16 | 1.2.0 | 2026-12-29 | Qua trang bằng nút hoặc vuốt ngang, không phải chạm vào hình | Trẻ hay chạm vào nhân vật, dễ qua trang ngoài ý muốn | Claude, khi làm màn đọc |
| D-17 | 1.2.0 | 2026-12-29 | Mở truyện thì về trang đang đọc dở; đọc xong thì lần sau bắt đầu lại từ đầu | Tiện đọc tiếp, và đọc lại được | Claude, khi làm màn đọc |
| D-18 | 1.3.0 | 2026-12-29 | "Bụi gai bốc cháy" trang 2 không nhắc thiên sứ của Chúa (Xh 3,2) | Giữ câu ngắn cho trẻ; tranh cũng không vẽ thiên sứ | Chủ dự án |
| D-19 | 1.4.0 | 2026-12-29 | Ngoại lệ một lần cho mục 9: gộp PR #1 và PR #2 (kèm PR ghi dòng này) khi CI chưa xanh | GitHub Actions không khởi động vì vấn đề thanh toán, không phải lỗi code; format, analyze và test đã chạy lại ngoài CI và đều qua. Các PR sau vẫn cần CI xanh | Chủ dự án |
| D-20 | 1.5.0 | 2026-12-29 | Có mũi tên chỉ vào người đang nói trong cảnh chibi; `Actor` thêm trường `character` | Sau này một cảnh có thể có nhiều người nói. D-13 vẫn giữ: sprite do `Actor` chỉ định | Chủ dự án (ý tưởng), Claude (cách làm) |
| D-21 | 1.5.0 | 2026-12-29 | Lời Thiên Chúa có khung sáng riêng, tên "Thiên Chúa" và ánh sáng chiếu trên tranh | Khung cũ chưa đủ rõ ai đang nói | Chủ dự án (ý tưởng), Claude (cách làm) |
| D-22 | 1.5.0 | 2026-12-29 | Tranh trong một truyện phải cùng thời điểm trong ngày; tranh và bìa "Bụi gai bốc cháy" đổi sang ban ngày | Cảnh chibi ban ngày mà toàn cảnh ban đêm gây khó hiểu | Chủ dự án |
| D-23 | 1.6.0 | 2026-12-29 | Chibi đứng yên chỉ gật đầu 1 pixel thay vì nhún cả người | Nhún cả người trông quá mạnh; 1 pixel là mức nhỏ nhất của tranh | Chủ dự án (ý tưởng), Claude (cách làm) |
| D-24 | 1.7.0 | 2026-12-29 | Giữ nguyên lời trang 6 "Bụi gai bốc cháy" (Xh 3,5), là ngoại lệ cho mục 3.1 | Câu này rất giống một bản dịch tiếng Việt; chủ dự án đã xem hai câu thay thế và chọn giữ câu cũ | Chủ dự án |
| D-25 | 1.8.0 | 2026-12-29 | CI chạy theo PR, bỏ qua PR chỉ sửa tài liệu, không kiểm lại trên `main` bộ file đã qua, có cache Gradle | Có kết quả nhanh hơn, bớt lượt chạy trùng; theo cách làm của repo busloop | Chủ dự án (yêu cầu), Claude (cách làm) |
| D-26 | 1.9.0 | 2026-12-29 | Màn danh sách dùng thẻ khung vàng, bìa to, có nguồn và tiến độ đọc. `catalog.json` thêm `reference` và `pageCount`; `schemaVersion` lên 2 | Menu cũ không cùng phong cách với màn đọc; trẻ chọn truyện bằng hình. Ghi trong catalog để một truyện hỏng không làm hỏng cả danh sách | Chủ dự án (duyệt bản mẫu), Claude (cách làm) |
| D-27 | 1.10.0 | 2026-12-29 | Nền app đổi từ xanh đậm sang xanh biển vừa, thẻ truyện màu giấy; dấu "Đã đọc" dùng nét mịn. Khung chữ màn đọc giữ màu tối | Sáng và thân thiện hơn với trẻ; đã thử xanh trời nhạt nhưng quá sáng. Khung chữ tối giúp lời Thiên Chúa (khung sáng, D-21) vẫn nổi bật | Chủ dự án (chọn màu trong ba phương án) |
| D-28 | 1.11.0 | 2026-12-29 | Mở app thấy trang chủ trước, bấm "Đọc truyện" mới vào danh sách. Icon app và trang chủ dùng chung hình quyển sách mở với thập giá vàng | Mở app gặp ngay danh sách thì thiếu một trang chủ đúng nghĩa; icon cũ là icon mặc định của Flutter | Chủ dự án (yêu cầu), Claude (thiết kế, cách làm) |
| D-29 | 1.12.0 | 2026-12-29 | Trang chủ có hai nút Cựu Ước và Tân Ước, mỗi nút mở danh sách của phần đó. Thay cho nút "Đọc truyện" ở D-28 | Vào thẳng phần muốn đọc | Chủ dự án (yêu cầu), Claude (cách làm) |
| D-30 | 1.13.0 | 2026-12-29 | Hai nút trang chủ có khung vàng, họa tiết nền và huy hiệu: Cựu Ước đỏ với hai bia đá, Tân Ước xanh với thập giá | Nút trơn chưa cùng độ trang trí với tranh trang chủ | Chủ dự án (yêu cầu), Claude (thiết kế) |
| D-31 | 1.14.0 | 2026-12-30 | Bỏ giới hạn tối đa 10 trang mỗi truyện; vẫn tối thiểu 5 trang | "Rẽ Biển Đỏ" phải lược nhiều đoạn và kém liền mạch khi gói trong 10 trang | Chủ dự án |
| D-32 | 1.15.0 | 2026-12-30 | Dãy ô chỉ trang luôn nằm một hàng, truyện dài thì ô thu nhỏ | Từ D-31 truyện không giới hạn số trang; "Bảy ngày sáng tạo" có 17 trang làm dãy ô xuống hai hàng | Chủ dự án (nêu vấn đề), Claude (cách làm) |
| D-33 | 1.16.0 | 2026-12-30 | Con vật biết nói trong câu chuyện cũng có tên và avatar trong khung hội thoại | Con rắn nói chuyện với E-và (St 3,1-5); trước đó `character` chỉ dành cho người | Chủ dự án |
| D-34 | 1.16.0 | 2026-12-30 | "A-đam và E-và" bỏ ý người vợ thèm muốn chồng và chồng thống trị vợ (St 3,16) | Khó hiểu với trẻ 6–10 tuổi | Chủ dự án |
| D-35 | 1.17.0 | 2027-01-02 | Thiên thần được vẽ thành nhân vật, có tên và avatar khi nói; không dùng khung lời Thiên Chúa | Thiên thần báo tin cho những người chăn chiên (Lc 2,10-14); trước đó `character` chỉ dành cho người và con vật biết nói | Chủ dự án |
| D-36 | 1.17.0 | 2027-01-02 | "Chúa Giáng Sinh" bỏ câu Lc 2,2 và tên hai miền ở Lc 2,4; thêm câu cho biết Hài Nhi là Chúa Giê-su; kể chuyện nhà trọ hết chỗ (cuối câu 2,7) trước lúc sinh; hang đá, bò và lừa chỉ có trong tranh | Bớt tên riêng khó nhớ; trẻ cần biết ngay Hài Nhi là ai (trong Lu-ca, đến 2,21 mới đặt tên); nhà trọ hết chỗ kể sớm thì liền mạch hơn; Lu-ca chỉ nhắc máng cỏ và nhà trọ | Chủ dự án |
| D-37 | 1.18.0 | 2027-01-02 | "Con tàu Nô-ê" bỏ lệnh cấm ăn thịt còn máu và luật đền mạng (St 9,4-6) | Khó với trẻ 6–10 tuổi | Chủ dự án (duyệt lời kể) |
| D-38 | 1.18.0 | 2027-01-02 | Đoạn nước lụt nói rõ mọi loài trên cạn đều chết nhưng chỉ trong một câu; tranh chỉ có tàu, mưa và nước, không vẽ người hay vật bị chìm | Áp dụng mục 3.7: kể nhẹ mà không đổi nội dung | Chủ dự án (duyệt lời kể) |
| D-39 | 1.19.0 | 2027-01-02 | Vẽ vòng thánh cho Chúa Giê-su, bà Ma-ri-a và ông Giu-se ở mọi truyện | Theo tranh Công giáo quen thuộc, trẻ nhận ra Thánh Gia ngay | Chủ dự án |
| D-40 | 1.20.0 | 2027-01-02 | Chuyện ba vua (Mt 2,1-12) là truyện riêng, tên "Ngôi Sao Dẫn Đường". Lời kể gọi họ là "mấy nhà chiêm tinh"; tranh vẽ ba người, không đội vương miện; gặp Hài Nhi trong nhà. Rút gọn lời ngôn sứ ở Mt 2,6 và không giải thích vì sao phải tránh vua Hê-rô-đê | Lu-ca không kể chuyện này; Mát-thêu không nói số người và không gọi họ là vua; lý do tránh vua đến Mt 2,13 mới kể | Chủ dự án (chọn làm truyện riêng, duyệt lời kể) |
