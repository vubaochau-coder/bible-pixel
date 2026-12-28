import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/features/library/library_screen.dart';
import 'package:biblepixel/strings.dart';
import 'package:material_ui/material_ui.dart';

class BiblePixelApp extends StatelessWidget {
  const BiblePixelApp({required this.repository, super.key});

  final StoryRepository repository;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: Strings.appName,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: const Color(0xFFE0963A),
          brightness: Brightness.dark,
          surface: const Color(0xFF18213F),
        ),
      ),
      home: LibraryScreen(repository: repository),
    );
  }
}
