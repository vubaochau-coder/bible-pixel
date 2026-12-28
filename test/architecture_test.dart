import 'dart:io';

import 'package:flutter_test/flutter_test.dart';

/// Luật phụ thuộc ở mục 5 của KIM_CHI_NAM.md.
void main() {
  // Thư mục -> những thư mục của dự án mà nó được import.
  const allowed = {
    'models': {'models'},
    'data': {'data', 'models'},
    'pixel': {'pixel', 'models'},
    'features': {'features', 'data', 'pixel', 'models', 'strings.dart'},
  };
  final import = RegExp(
    r'''^(?:import|export) ['"]([^'"]+)['"]''',
    multiLine: true,
  );

  test('chỉ import theo chiều đã định', () {
    final errors = <String>[];
    for (final file in Directory('lib').listSync(recursive: true)) {
      if (file is! File || !file.path.endsWith('.dart')) continue;
      final parts = file.uri.pathSegments.skip(1).toList();
      final layer = parts.first;
      if (parts.length == 1) continue; // main.dart, app.dart, strings.dart
      final rule = allowed[layer];
      if (rule == null) {
        errors.add('${file.path}: thư mục "$layer" chưa có trong kiến trúc');
        continue;
      }
      for (final match in import.allMatches(file.readAsStringSync())) {
        final uri = Uri.parse(match[1]!);
        final bool bad;
        if (uri.scheme == 'package' && uri.pathSegments[0] == 'biblepixel') {
          final target = uri.pathSegments.skip(1).toList();
          final otherFeature =
              layer == 'features' &&
              target[0] == 'features' &&
              target[1] != parts[1];
          bad = !rule.contains(target[0]) || otherFeature;
        } else {
          // models/ là Dart thuần.
          bad = layer == 'models' && (uri.scheme != 'dart' || uri.path == 'ui');
        }
        if (bad) errors.add('${file.path}: không được import $uri');
      }
    }
    expect(errors, isEmpty);
  });
}
