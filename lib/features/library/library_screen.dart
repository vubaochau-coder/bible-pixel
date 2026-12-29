import 'package:biblepixel/data/story_repository.dart';
import 'package:biblepixel/models/catalog.dart';
import 'package:biblepixel/strings.dart';
import 'package:material_ui/material_ui.dart';

/// Danh sách truyện. Bản khung: chỉ có chữ, chưa có bìa và chưa mở truyện.
class LibraryScreen extends StatefulWidget {
  const LibraryScreen({required this.repository, super.key});

  final StoryRepository repository;

  @override
  State<LibraryScreen> createState() => _LibraryScreenState();
}

class _LibraryScreenState extends State<LibraryScreen> {
  late final Future<Catalog> _catalog = _load();

  Future<Catalog> _load() async {
    try {
      return await widget.repository.loadCatalog();
    } on Object catch (error, stack) {
      FlutterError.reportError(
        FlutterErrorDetails(exception: error, stack: stack),
      );
      rethrow;
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text(Strings.appName)),
      body: FutureBuilder(
        future: _catalog,
        builder: (context, snapshot) {
          if (snapshot.hasError) {
            return const Center(child: Text(Strings.loadFailed));
          }
          final catalog = snapshot.data;
          if (catalog == null) {
            return const Center(child: CircularProgressIndicator());
          }
          if (catalog.stories.isEmpty) {
            return const Center(child: Text(Strings.noStories));
          }
          return ListView(
            children: [
              ..._section(
                Strings.oldTestament,
                catalog.of(Testament.oldTestament),
              ),
              ..._section(
                Strings.newTestament,
                catalog.of(Testament.newTestament),
              ),
            ],
          );
        },
      ),
    );
  }

  List<Widget> _section(String title, List<StorySummary> stories) => [
    if (stories.isNotEmpty) ...[
      Padding(
        padding: const EdgeInsets.fromLTRB(16, 24, 16, 8),
        child: Text(title, style: Theme.of(context).textTheme.titleLarge),
      ),
      for (final story in stories) ListTile(title: Text(story.title)),
    ],
  ];
}
