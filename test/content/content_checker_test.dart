import 'package:flutter_test/flutter_test.dart';

import '../support/content_checker.dart';
import '../support/fake_bundle.dart';
import '../support/sample_content.dart';

/// Chắc chắn bộ kiểm tra thật sự bắt được lỗi.
void main() {
  test('nội dung mẫu hợp lệ', () async {
    expect(await checkContent(SampleContent().bundle()), isEmpty);
  });

  final cases = <String, (void Function(SampleContent), String)>{
    'trùng id truyện': (
      (c) {
        final stories = c.catalog['stories']! as List<Json>;
        stories.add({...stories.first});
      },
      'trùng id',
    ),
    'tên truyện không khớp': ((c) => c.story['title'] = 'Khác', 'khác tên'),
    'nguồn không khớp': (
      (c) => c.story['reference'] = 'Xuất Hành 4',
      'khác nguồn',
    ),
    'số trang không khớp': (
      (c) => (c.catalog['stories']! as List<Json>).first['pageCount'] = 6,
      'catalog ghi 6 trang, truyện có 5',
    ),
    'quá ít trang': ((c) => c.pages.removeLast(), 'có 4 trang'),
    'trang quá dài': (
      (c) => c.text(0)['body'] = List.filled(26, 'từ').join(' '),
      '26 từ',
    ),
    'nhân vật không tồn tại': (
      (c) => c.text(1)['character'] = 'aaron',
      'không có nhân vật "aaron"',
    ),
    'sprite không tồn tại': (
      (c) => c.actor(0)['sprite'] = 'camel',
      'không có sprite "camel"',
    ),
    'clip không tồn tại': (
      (c) => c.actor(0)['clip'] = 'fly',
      'không có clip "fly"',
    ),
    'nhân vật đứng ngoài cảnh': ((c) => c.actor(0)['x'] = 91, 'ngoài cảnh'),
    'khung hình vượt quá ảnh': (
      (c) => c.sprite('moses')['clips'] = {
        'idle': [0, 2],
      },
      'chỉ có 2 khung hình',
    ),
    'thiếu ảnh nền': (
      (c) => c.images.remove('assets/art/backgrounds/desert.png'),
      'không tìm thấy ảnh backgrounds/desert.png',
    ),
    'thiếu ảnh bìa': (
      (c) => c.images.remove('assets/art/covers/burning_bush.png'),
      'không tìm thấy ảnh covers/burning_bush.png',
    ),
    'avatar sai cỡ': (
      (c) => c.images['assets/art/avatars/moses.png'] = png(64, 64),
      'phải là 48×48',
    ),
    'người nói không có mặt trong cảnh': (
      (c) => c.actor(1).remove('character'),
      'phải gắn với đúng một actor, hiện có 0',
    ),
    'actor gắn với nhân vật lạ': (
      (c) => c.actor(0)['character'] = 'aaron',
      'nhân vật lạ "aaron"',
    ),
    'dùng sprite nhỏ làm toàn cảnh': (
      (c) => c.scene(2).addAll({'sprite': 'moses', 'clip': 'idle'}),
      'sai kích thước',
    ),
  };

  for (final MapEntry(key: name, value: (breakIt, message)) in cases.entries) {
    test('bắt lỗi: $name', () async {
      final content = SampleContent();
      breakIt(content);
      expect(await checkContent(content.bundle()), contains(contains(message)));
    });
  }
}
