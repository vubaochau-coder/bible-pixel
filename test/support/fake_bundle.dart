import 'dart:convert';
import 'dart:io';

import 'package:flutter/services.dart';

/// Bộ tài nguyên trong bộ nhớ: giá trị là [String] hoặc [Uint8List].
class FakeBundle extends CachingAssetBundle {
  FakeBundle(this.files);

  final Map<String, Object> files;

  @override
  Future<ByteData> load(String key) async {
    if (key == 'AssetManifest.bin') {
      // `Image.asset` cần; để trống nghĩa là không có bản ảnh theo mật độ.
      return const StandardMessageCodec().encodeMessage(<String, Object>{})!;
    }
    final content = files[key];
    final bytes = switch (content) {
      final String text => utf8.encode(text),
      final Uint8List data => data,
      _ => throw StateError('Không có file $key'),
    };
    return ByteData.sublistView(bytes);
  }
}

/// Một file PNG trong suốt, hợp lệ.
Uint8List png(int width, int height) {
  final header = ByteData(13)
    ..setUint32(0, width)
    ..setUint32(4, height)
    ..setUint8(8, 8) // 8 bit mỗi kênh
    ..setUint8(9, 6); // RGBA
  final pixels = Uint8List((width * 4 + 1) * height);
  return Uint8List.fromList([
    0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A, //
    ..._chunk('IHDR', header.buffer.asUint8List()),
    ..._chunk('IDAT', zlib.encode(pixels)),
    ..._chunk('IEND', const []),
  ]);
}

List<int> _chunk(String type, List<int> data) {
  final body = [...ascii.encode(type), ...data];
  var crc = 0xFFFFFFFF;
  for (final byte in body) {
    crc ^= byte;
    for (var i = 0; i < 8; i++) {
      crc = crc.isOdd ? (crc >> 1) ^ 0xEDB88320 : crc >> 1;
    }
  }
  return [..._uint32(data.length), ...body, ..._uint32(crc ^ 0xFFFFFFFF)];
}

List<int> _uint32(int value) =>
    (ByteData(4)..setUint32(0, value)).buffer.asUint8List();
