import 'dart:convert';

import 'fake_bundle.dart';

typedef Json = Map<String, Object?>;

/// Một bộ nội dung mẫu hợp lệ, có đủ mọi loại cảnh và chữ.
/// Test sửa từng phần để tạo lỗi.
class SampleContent {
  final Json catalog = {
    'schemaVersion': 2,
    'stories': <Json>[
      {
        'id': 'burning_bush',
        'title': 'Bụi gai bốc cháy',
        'reference': 'Xuất Hành 3,1-12',
        'pageCount': 5,
        'testament': 'old',
        'cover': 'burning_bush',
      },
    ],
  };

  final Json characters = {
    'schemaVersion': 2,
    'characters': {
      'moses': {'name': 'Mô-sê', 'avatar': 'moses'},
    },
  };

  final Json sprites = {
    'schemaVersion': 2,
    'sprites': {
      'home': {
        'image': 'home/home.png',
        'frameWidth': 90,
        'frameHeight': 200,
        'clips': {
          'loop': [0, 1],
        },
      },
      'moses': {
        'image': 'characters/moses.png',
        'frameWidth': 24,
        'frameHeight': 24,
        'clips': {
          'idle': [0, 1],
        },
      },
      'bush_night': {
        'image': 'panoramas/bush_night.png',
        'frameWidth': 180,
        'frameHeight': 240,
        'clips': {
          'loop': [0, 1],
        },
      },
    },
  };

  late final List<Json> pages = [
    _page(_chibi(), {
      'type': 'narration',
      'title': 'Bụi gai bốc cháy',
      'body': 'Bỗng ông thấy một bụi gai đang cháy rực.',
    }),
    _page(_chibi(), {
      'type': 'dialogue',
      'character': 'moses',
      'body': 'Lạ quá!',
    }),
    _page(
      {'type': 'panorama', 'sprite': 'bush_night', 'clip': 'loop'},
      {'type': 'divine', 'body': 'Mô-sê! Mô-sê!'},
    ),
    _page(_chibi(), {
      'type': 'dialogue',
      'character': 'moses',
      'body': 'Dạ, con đây.',
    }),
    _page(_chibi(), {'type': 'narration', 'body': 'Mô-sê che mặt đi.'}),
  ];

  late final Json story = {
    'schemaVersion': 2,
    'id': 'burning_bush',
    'title': 'Bụi gai bốc cháy',
    'reference': 'Xuất Hành 3,1-12',
    'pages': pages,
  };

  final Map<String, Object> images = {
    'assets/art/avatars/moses.png': png(48, 48),
    'assets/art/backgrounds/desert.png': png(90, 120),
    'assets/art/characters/moses.png': png(48, 24),
    'assets/art/covers/burning_bush.png': png(48, 48),
    'assets/art/home/home.png': png(180, 200),
    'assets/art/home/new_testament.png': png(24, 24),
    'assets/art/home/old_testament.png': png(24, 24),
    'assets/art/panoramas/bush_night.png': png(360, 240),
  };

  FakeBundle bundle() => FakeBundle({
    'assets/catalog.json': jsonEncode(catalog),
    'assets/characters.json': jsonEncode(characters),
    'assets/sprites.json': jsonEncode(sprites),
    'assets/stories/burning_bush.json': jsonEncode(story),
    ...images,
  });

  Json scene(int page) => pages[page]['scene']! as Json;
  Json text(int page) => pages[page]['text']! as Json;
  Json actor(int page) => (scene(page)['actors']! as List<Json>).first;
  Json sprite(String id) => (sprites['sprites']! as Json)[id]! as Json;

  static Json _page(Json scene, Json text) => {
    'verse': 'Xh 3,2',
    'scene': scene,
    'text': text,
  };

  static Json _chibi() => {
    'type': 'chibi',
    'background': 'desert',
    'actors': <Json>[
      {
        'sprite': 'moses',
        'clip': 'idle',
        'x': 36,
        'y': 72,
        'flip': true,
        'character': 'moses',
      },
    ],
  };
}
