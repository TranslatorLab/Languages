# TranslatorLAB · Community translations

**Help translate game menus into your language.** Even one familiar button label helps. You can edit directly on GitHub with no programming experience.

**欢迎帮忙翻译游戏菜单。** 每次只填一个熟悉的按钮也可以。请在 GitHub 上选择语言文件，点击铅笔编辑，提交 Pull Request。

[Game menus](menus) · [App interface](locales) · [Language codes](languages.json) · [Report a wording problem](../../issues/new)

## Game menus

1. Open [menus](menus) and pick your language. For example, [日本語](menus/ja.json), [Deutsch](menus/de.json), [Español](menus/es.json) or [Français](menus/fr.json).
2. Translate the value on the right. Keep the English key on the left unchanged. The [简体中文 example](menus/zh-CN.json) shows all 44 labels.
3. Use familiar game terminology. **Save** stores game progress. **Load** restores a saved game. **Load Day** restores progress for that day. Leave uncertain entries empty.
4. Click **Propose changes** and open a pull request. Tell us the language and the buttons you checked. Please leave out private data, game scripts, logs and account details.

These entries apply only to recognized system menus. They never define translations for story choices or dialogue. Empty values are skipped. Contributions are welcome for all listed languages. Game output also depends on engine and font support.

## App interface

Edit [locales](locales) for settings, buttons and release notes. Keep formatting fields such as `{0:N0}` exactly as written. Empty strings use English. The initial translations were drafted with Codex and need native-speaker review. English and both Chinese interface variants ship with the app.

## Check a contribution

Run `python build.py` with Python 3.10 or later. No packages or credentials are required. The validator checks duplicate keys, placeholders, markup and file structure. To generate unsigned JSON for inspection, run `python build.py out`.

## How the app receives changes

A maintainer reviews the text, builds the JSON and signs a release index separately. A pull request cannot publish a translation directly. The client reads [the signed index](https://github.com/TranslatorLab/Languages/releases/latest/download/languages.json), then fetches the selected locale and the compact menu dictionary from the matching release. The app verifies the signature and file hashes before replacing its offline cache.

Only translation resources and the validation tool are maintained here. [Client update notes](https://github.com/TranslatorLab/Updates/releases) are published separately.

## Code license

Copyright TranslatorLAB contributors. The original build.py is licensed under [GPL-3.0-only](LICENSE), without warranty. Mark modified versions and provide the corresponding source when redistributing as required by the license. This grant does not cover third-party models, data or branding. Forks may identify their origin without implying official endorsement.
