import 'package:biblepixel/models/character.dart';
import 'package:biblepixel/models/page_text.dart';
import 'package:biblepixel/pixel/pixel_widgets.dart';
import 'package:biblepixel/pixel/sprite_cache.dart';
import 'package:biblepixel/strings.dart';
import 'package:flutter/widgets.dart';

String avatarPath(Character character) => 'avatars/${character.avatar}.png';

/// Giữ các tên có gạch nối như "Khô-rếp" trên cùng một dòng, bằng ký tự
/// không hiện hình cấm ngắt dòng ở hai bên dấu gạch.
String keepNamesWhole(String text) => text.replaceAllMapped(
  RegExp(r'(?<=\p{L})-(?=\p{L})', unicode: true),
  (_) => '\u2060-\u2060',
);

/// Khung chữ của một trang; [footer] là hàng nút ở dưới.
class PageTextBox extends StatelessWidget {
  const PageTextBox({
    required this.text,
    required this.characters,
    required this.images,
    required this.footer,
    super.key,
  });

  static const _body = TextStyle(
    color: PixelColors.text,
    fontSize: 20,
    height: 1.4,
  );
  static const _heading = TextStyle(
    color: PixelColors.goldLight,
    fontSize: 22,
    height: 1.3,
    fontWeight: FontWeight.bold,
  );

  final PageText text;
  final Map<String, Character> characters;
  final SpriteCache images;
  final Widget footer;

  @override
  Widget build(BuildContext context) {
    final text = this.text;
    return PixelPanel(
      color: text is DivineSpeech ? PixelColors.light : PixelColors.navy,
      radiant: text is DivineSpeech,
      child: Column(
        children: [
          Expanded(
            child: Align(
              alignment: text is DivineSpeech
                  ? Alignment.center
                  : Alignment.topLeft,
              child: SingleChildScrollView(
                key: ObjectKey(text), // sang trang thì cuộn lại từ đầu
                child: switch (text) {
                  Narration(:final title, :final body) => Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      if (title != null)
                        Padding(
                          padding: const EdgeInsets.only(bottom: 8),
                          child: _text(title, _heading),
                        ),
                      _text(body, _body),
                    ],
                  ),
                  Dialogue(:final characterId, :final body) => _dialogue(
                    characters[characterId]!,
                    body,
                  ),
                  DivineSpeech(:final body) => Column(
                    children: [
                      Text(
                        Strings.divineSpeaker,
                        style: _heading.copyWith(
                          color: PixelColors.divineHeading,
                        ),
                      ),
                      const SizedBox(height: 8),
                      _text(
                        body,
                        _body.copyWith(
                          color: PixelColors.lightText,
                          fontSize: 23,
                          fontWeight: FontWeight.bold,
                        ),
                        align: TextAlign.center,
                      ),
                    ],
                  ),
                },
              ),
            ),
          ),
          const SizedBox(height: 8),
          footer,
        ],
      ),
    );
  }

  Widget _text(String text, TextStyle style, {TextAlign? align}) => Text(
    keepNamesWhole(text),
    semanticsLabel: text,
    style: style,
    textAlign: align,
  );

  Widget _dialogue(Character speaker, String body) => Row(
    crossAxisAlignment: CrossAxisAlignment.start,
    children: [
      Container(
        width: 102,
        height: 102,
        decoration: BoxDecoration(
          border: Border.all(color: PixelColors.gold, width: 3),
        ),
        child: RawImage(
          image: images[avatarPath(speaker)],
          fit: BoxFit.fill,
          filterQuality: FilterQuality.none,
        ),
      ),
      const SizedBox(width: 12),
      Expanded(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            _text(speaker.name, _heading),
            const SizedBox(height: 4),
            _text(body, _body),
          ],
        ),
      ),
    ],
  );
}
