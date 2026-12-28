import 'package:biblepixel/app.dart';
import 'package:biblepixel/data/story_repository.dart';
import 'package:flutter/services.dart';
import 'package:material_ui/material_ui.dart';

void main() {
  runApp(BiblePixelApp(repository: StoryRepository(rootBundle)));
}
