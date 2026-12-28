/// Phần chữ của một trang.
sealed class PageText {
  const PageText(this.body);

  final String body;
}

/// Lời kể.
final class Narration extends PageText {
  const Narration(super.body, {this.title});

  final String? title;
}

/// Lời một nhân vật, hiển thị kèm avatar.
final class Dialogue extends PageText {
  const Dialogue(super.body, {required this.characterId});

  final String characterId;
}

/// Lời Thiên Chúa: khung riêng, không có avatar.
final class DivineSpeech extends PageText {
  const DivineSpeech(super.body);
}
