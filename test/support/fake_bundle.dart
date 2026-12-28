import 'dart:convert';

import 'package:flutter/services.dart';

/// Bộ tài nguyên trong bộ nhớ: giá trị là [String] hoặc [Uint8List].
class FakeBundle extends CachingAssetBundle {
  FakeBundle(this.files);

  final Map<String, Object> files;

  @override
  Future<ByteData> load(String key) async {
    final content = files[key];
    final bytes = switch (content) {
      final String text => utf8.encode(text),
      final Uint8List data => data,
      _ => throw StateError('Không có file $key'),
    };
    return ByteData.sublistView(bytes);
  }
}

/// Phần đầu của một file PNG, đủ để đọc kích thước.
Uint8List pngHeader(int width, int height) {
  final data = ByteData(24)
    ..setUint32(0, 0x89504E47)
    ..setUint32(4, 0x0D0A1A0A)
    ..setUint32(8, 13)
    ..setUint32(12, 0x49484452)
    ..setUint32(16, width)
    ..setUint32(20, height);
  return data.buffer.asUint8List();
}
