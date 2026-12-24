# beos-obsidian-theme

A BeOS R5 inspired theme for [Obsidian](https://obsidian.md), with matching
colors for iTerm2 and VS Code.

![The theme in light mode](screenshot.png)

## Features

- Yellow title tabs, only as wide as their titles, with the close box on the left
- Blue desktop, gray beveled panels and white documents
- Tracker-style file list with folder and page icons
- Callouts drawn as small windows
- Check boxes with a blue X, and chunky scroll bars
- Light mode, plus a "night" mode that the original OS never had

## Install in Obsidian

Copy `manifest.json` and `theme.css` into `<your vault>/.obsidian/themes/BeOS/`,
then choose **BeOS** under Settings → Appearance → Themes.

## Fonts

The theme uses Swiss 721 if you have it, and falls back to Helvetica Neue or
Arimo. Fonts chosen in Obsidian's own settings take priority.

## iTerm2

```sh
./iterm2/install.py
```

This adds a "BeOS" profile with yellow tabs that follows the system's light or
dark setting. Fonts and keys come from your "Default" profile. To use only the
colors, import a file from `iterm2/` under Settings → Profiles → Colors.

## VS Code

```sh
./vscode/install.sh
```

Then pick **BeOS Light** or **BeOS Night** as the color theme. VS Code themes set
colors only, so tabs keep their usual shape.

After changing the palette in `build.py`, run it to regenerate both.

## Note

This is an unofficial fan project, not affiliated with the owners of BeOS.
