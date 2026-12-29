import 'dart:convert';

/// Dữ liệu truyện sai. Thông báo nêu rõ file và vị trí để sửa được ngay.
final class ContentException implements Exception {
  const ContentException(this.file, this.path, this.message);

  final String file;
  final String path;
  final String message;

  @override
  String toString() => '$file, ${path.isEmpty ? 'gốc' : path}: $message';
}

/// Đọc JSON có kiểm tra kiểu, nhớ vị trí hiện tại để báo lỗi.
final class JsonNode {
  const JsonNode._(this.file, this.path, this._value);

  factory JsonNode.parse(String file, String source) {
    try {
      return JsonNode._(file, '', jsonDecode(source) as Object?);
    } on FormatException catch (e) {
      throw ContentException(file, '', 'JSON hỏng: ${e.message}');
    }
  }

  final String file;
  final String path;
  final Object? _value;

  Never fail(String message) => throw ContentException(file, path, message);

  Map<String, Object?> get _object {
    final value = _value;
    return value is Map<String, Object?> ? value : fail('phải là object');
  }

  bool has(String key) => _object.containsKey(key);

  JsonNode operator [](String key) {
    final object = _object;
    final child = path.isEmpty ? key : '$path.$key';
    if (!object.containsKey(key)) {
      throw ContentException(file, child, 'thiếu trường này');
    }
    return JsonNode._(file, child, object[key]);
  }

  /// Chặn trường gõ sai tên bị bỏ qua trong im lặng.
  void allowOnly(Set<String> keys) {
    final unknown = _object.keys.toSet().difference(keys);
    if (unknown.isNotEmpty) fail('trường không hợp lệ: ${unknown.join(', ')}');
  }

  String get string {
    final value = _value;
    if (value is! String || value.trim().isEmpty) {
      fail('phải là chuỗi không rỗng');
    }
    return value;
  }

  int get integer {
    final value = _value;
    return value is int ? value : fail('phải là số nguyên');
  }

  bool get boolean {
    final value = _value;
    return value is bool ? value : fail('phải là true hoặc false');
  }

  List<JsonNode> get list {
    final value = _value;
    if (value is! List<Object?>) fail('phải là danh sách');
    return [
      for (final (i, item) in value.indexed)
        JsonNode._(file, '$path[$i]', item),
    ];
  }

  Map<String, JsonNode> get entries => {
    for (final key in _object.keys) key: this[key],
  };
}
