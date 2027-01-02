# A Link to the Past (Triforge) — Community Dialogue Packs

Standalone external dialogue packs (**382/382 dialogues**) for **[Triforge](https://github.com/Lejiww/Triforge)** (*The Legend of Zelda: A Link to the Past*), built for **[Multi-Language Localization](https://github.com/ItsH3x/MultiLanguageLocalization)**.

> **Note:** This repository is a **standalone external collection of dialogue packs** and is not part of the official Triforge mod catalogue.

## Available Dialogue Packs

| Locale | Language | Script Style | Dialogues | Download (`.zip`) | Author |
|---|---|---|---|---|---|
| `es-419` | **Español (Latinoamérica)** | Faithful to Japanese (*Kamigami no Triforce*) + modern canonical *Zelda* glossary | 382 / 382 | [`ALttP-es-419-DialoguePack-1.0.0.zip`](https://github.com/ItsH3x/ALttP-DialoguePacks/releases/latest) | ItsH3x |
| `en` | **English (Japanese-Faithful)** | Retranslated from Japanese (*Kamigami no Triforce*), restoring Seven Sages, Sacred Realm, Ganondorf, Uncle's true words, and modern item names | 382 / 382 | [`ALttP-en-DialoguePack-1.0.0.zip`](https://github.com/ItsH3x/ALttP-DialoguePacks/releases/latest) | ItsH3x |

## Requirements
- **[Multi-Language Localization](https://github.com/ItsH3x/MultiLanguageLocalization)** (handles menus, File Select, HUD, custom glyphs, and direct `.zip` loading & merging).
- Optional: **[Dynamic Controller Prompts](https://github.com/ItsH3x/DynamicControllerPrompts)** to resolve `{btn:...}` tokens live to your current keyboard or controller bindings.

## Installation (No Unzipping or ROM Patching)
1. Download the `.zip` for your language from **[Releases](https://github.com/ItsH3x/ALttP-DialoguePacks/releases/latest)**.
2. Open Triforge and go to **Options > Mods > Game Language** (*Opciones > Mods > Idioma del juego*).
3. Click **Open Languages folder** (*Abrir carpeta de idiomas*) and drop the `.zip` directly inside `Languages/`.
4. Click **Reload language packs** (*Recargar paquetes de idioma*) and pick your language.

*(No need to unzip — `Multi-Language Localization` reads `.zip` packs directly and merges them cleanly with any bundled menus sharing the same locale code.)*

## Contributing a New Language Pack (Pull Requests Welcome!)
Want to add a dialogue pack for **Portuguese (`pt-br`)**, **French (`fr`)**, **German (`de`)**, **Italian (`it`)**, **Spain Spanish (`es`)**, or another language?

1. In Triforge, click **Export JSON template** inside **Options > Mods > Game Language** to generate starter templates from your own ROM (`Languages/_template/`).
2. Create a folder named after your BCP 47 locale code (matching Triforge's launcher, e.g. `pt-br/`, `fr/`, `de/`, `es/`) containing:
   - `manifest.json`
   - `dialogue.json`
   - `menu.json` *(optional, or submit menus/glyphs directly to [MultiLanguageLocalization](https://github.com/ItsH3x/MultiLanguageLocalization)!)*
   - `font.json` *(optional custom 8×16 glyphs)*
3. Keep manual-layout dialogue lines **≤ 30 visible characters** (counting `[Name]` as 6) and use `{btn:Action}`, `{btn:Sword}`, `{btn:Item}`, `{btn:Map}` instead of hardcoded SNES button letters.
4. Open a Pull Request here — contributors are credited in the table above and in their pack's `manifest.json`!
