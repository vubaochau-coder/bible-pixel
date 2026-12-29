import 'package:biblepixel/app.dart';
import 'package:biblepixel/data/progress_store.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(
    BiblePixelApp(bundle: rootBundle, progress: await ProgressStore.open()),
  );
}
