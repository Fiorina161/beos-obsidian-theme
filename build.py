#!/usr/bin/env python3
"""Generate the iTerm2 and VS Code themes from the palette in theme.css.

theme.css and manifest.json (Obsidian) are written by hand; keep PALETTE in step
with the colours there.
"""
import json
import plistlib
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PALETTE = {
    "light": {
        "name": "BeOS Light",
        "desktop": "#336698", "panel": "#d8d8d8", "panel_light": "#ebebeb",
        "panel_dark": "#c4c4c4", "document": "#ffffff", "shade": "#989898",
        "edge": "#606060", "tab": "#ffcb00", "ink": "#101010", "muted": "#444444",
        "faint": "#767676", "link": "#0000b8",
        "tab_idle": "#336698", "tab_idle_text": "#e0e0e0", "select": "#b4c8e4",
        "row": "#a8a8a8", "stripe": "#f2f2f2",
        "red": "#be1e1e", "orange": "#b05800", "yellow": "#8f7000",
        "green": "#167a34", "cyan": "#007080", "blue": "#336698",
        "purple": "#6e40a0",
        # ANSI 0-15
        "ansi": ["#000000", "#be1e1e", "#167a34", "#8f7000", "#336698", "#6e40a0",
                 "#007080", "#989898", "#606060", "#d42a2a", "#1e9240", "#a88400",
                 "#0000d0", "#b03070", "#008a9c", "#b0b0b0"],
    },
    "night": {
        "name": "BeOS Night",
        "desktop": "#1b344d", "panel": "#3a3a3a", "panel_light": "#474747",
        "panel_dark": "#2e2e2e", "document": "#1e1e1e", "shade": "#1c1c1c",
        "edge": "#101010", "tab": "#d9ad00", "ink": "#e4e4e4", "muted": "#bcbcbc",
        "faint": "#8c8c8c", "link": "#8fb8ff",
        "tab_idle": "#3a3a3a", "tab_idle_text": "#e4e4e4", "select": "#3d5578",
        "row": "#626262", "stripe": "#262626",
        "red": "#f48076", "orange": "#eca258", "yellow": "#e8c850",
        "green": "#78c882", "cyan": "#64c4d0", "blue": "#84b2e0",
        "purple": "#ba9ae4",
        "ansi": ["#3a3a3a", "#f48076", "#78c882", "#e8c850", "#84b2e0", "#ba9ae4",
                 "#64c4d0", "#bcbcbc", "#8c8c8c", "#ff9d94", "#96e0a0", "#ffe070",
                 "#8fb8ff", "#e88cbc", "#86dce6", "#ffffff"],
    },
}


# ---------- iTerm2 ----------

def iterm_colours(p):
    def colour(value):
        r, g, b = (int(value[i:i + 2], 16) / 255 for i in (1, 3, 5))
        return {"Color Space": "sRGB", "Red Component": r, "Green Component": g,
                "Blue Component": b, "Alpha Component": 1.0}

    named = {f"Ansi {i} Color": value for i, value in enumerate(p["ansi"])}
    named.update({
        "Background Color": p["document"],
        "Foreground Color": p["ink"],
        "Bold Color": p["ink"],
        "Cursor Color": p["ink"],
        "Cursor Text Color": p["document"],
        "Cursor Guide Color": p["stripe"],
        "Selection Color": p["select"],
        "Selected Text Color": p["ink"],
        "Link Color": p["link"],
        "Badge Color": p["desktop"],
        "Tab Color": p["tab"],
    })
    return {key: colour(value) for key, value in named.items()}


def build_iterm():
    base = ROOT / "iterm2"
    base.mkdir(exist_ok=True)
    both = iterm_colours(PALETTE["light"])  # unsuffixed keys: used without separate modes
    # iTerm2 calls the two appearances Light and Dark
    for mode, suffix in (("light", "Light"), ("night", "Dark")):
        colours = iterm_colours(PALETTE[mode])
        (base / f"{PALETTE[mode]['name']}.itermcolors").write_bytes(plistlib.dumps(colours))
        both.update({f"{key} ({suffix})": value for key, value in colours.items()})
    (base / "BeOS.itermcolors").write_bytes(plistlib.dumps(both))


# ---------- VS Code ----------

def vscode_theme(mode):
    p = PALETTE[mode]
    black = "#000000"  # text on yellow

    colors = {
        "foreground": p["ink"],
        "descriptionForeground": p["muted"],
        "disabledForeground": p["faint"],
        "errorForeground": p["red"],
        "icon.foreground": p["muted"],
        "focusBorder": p["desktop"],
        "contrastBorder": None,
        "widget.border": p["edge"],
        "widget.shadow": "#00000059",
        "selection.background": p["select"],
        "textLink.foreground": p["link"],
        "textLink.activeForeground": p["link"],
        "textBlockQuote.background": p["stripe"],
        "textBlockQuote.border": p["shade"],
        "textCodeBlock.background": p["stripe"],
        "editor.background": p["document"],
        "editor.foreground": p["ink"],
        "editorLineNumber.foreground": p["faint"],
        "editorLineNumber.activeForeground": p["ink"],
        "editorCursor.foreground": p["ink"],
        "editor.selectionBackground": p["select"],
        "editor.inactiveSelectionBackground": p["select"] + "80",
        "editor.findMatchBackground": p["tab"] + "99",
        "editor.findMatchHighlightBackground": p["tab"] + "4d",
        "editor.lineHighlightBackground": p["stripe"] + "80",
        "editorIndentGuide.background1": p["panel"],
        "editorIndentGuide.activeBackground1": p["shade"],
        "editorGutter.addedBackground": p["green"],
        "editorGutter.modifiedBackground": p["blue"],
        "editorGutter.deletedBackground": p["red"],
        "editorError.foreground": p["red"],
        "editorWarning.foreground": p["orange"],
        "editorInfo.foreground": p["blue"],
        "editorWidget.background": p["panel"],
        "editorWidget.border": p["edge"],
        "editorSuggestWidget.background": p["panel"],
        "editorSuggestWidget.selectedBackground": p["row"],
        "editorSuggestWidget.selectedForeground": p["ink"],
        "editorSuggestWidget.highlightForeground": p["link"],
        "editorGroup.border": p["edge"],
        # Yellow title tabs on the blue desktop
        "editorGroupHeader.tabsBackground": p["desktop"],
        "editorGroupHeader.tabsBorder": p["panel"],
        # newer VS Code layouts read these instead of the tab.* colours
        "modernEditorTab.activeBackground": p["tab"],
        "modernEditorTab.activeForeground": black,
        "modernEditorTab.activeHoverBackground": p["tab"],
        "modernEditorTab.activeActionBackground": p["tab"],
        "modernEditorTab.inactiveBackground": p["tab_idle"],
        "modernEditorTab.hoverBackground": p["panel_light"],
        "modernEditorTab.hoverForeground": p["ink"],
        "tab.activeBackground": p["tab"],
        "tab.activeForeground": black,
        "tab.unfocusedActiveBackground": p["tab"],
        "tab.unfocusedActiveForeground": black,
        "tab.inactiveBackground": p["tab_idle"],
        "tab.inactiveForeground": p["tab_idle_text"],
        "tab.unfocusedInactiveBackground": p["tab_idle"],
        "tab.unfocusedInactiveForeground": p["tab_idle_text"],
        "tab.hoverBackground": p["panel_light"],
        "tab.hoverForeground": p["ink"],
        "tab.border": p["edge"],
        "breadcrumb.background": p["panel"],
        "breadcrumb.foreground": p["muted"],
        "breadcrumb.focusForeground": p["ink"],
        "titleBar.activeBackground": p["desktop"],
        "titleBar.activeForeground": "#ffffff",
        "titleBar.inactiveBackground": p["desktop"],
        "titleBar.inactiveForeground": "#c8d4e0",
        "commandCenter.background": p["panel"],
        "commandCenter.foreground": p["ink"],
        "commandCenter.activeBackground": p["panel_light"],
        "commandCenter.activeForeground": p["ink"],
        "commandCenter.border": p["edge"],
        "activityBar.background": p["panel"],
        "activityBar.foreground": p["ink"],
        "activityBar.inactiveForeground": p["faint"],
        "activityBar.border": p["edge"],
        "activityBar.activeBorder": p["tab"],
        "activityBar.activeBackground": p["panel_light"],
        "activityBarBadge.background": p["desktop"],
        "activityBarBadge.foreground": "#ffffff",
        "badge.background": p["panel_dark"],
        "badge.foreground": p["ink"],
        # Sidebar as a Tracker window
        "sideBar.background": p["document"],
        "sideBar.foreground": p["ink"],
        "sideBar.border": p["edge"],
        "sideBarTitle.foreground": p["muted"],
        "sideBarSectionHeader.background": p["panel"],
        "sideBarSectionHeader.foreground": p["ink"],
        "sideBarSectionHeader.border": p["shade"],
        "panel.background": p["document"],
        "panel.border": p["edge"],
        "panelTitle.activeForeground": p["ink"],
        "panelTitle.activeBorder": p["tab"],
        "statusBar.background": p["panel"],
        "statusBar.foreground": p["ink"],
        "statusBar.border": p["edge"],
        "statusBar.noFolderBackground": p["panel"],
        "statusBar.debuggingBackground": p["tab"],
        "statusBar.debuggingForeground": black,
        "statusBarItem.remoteBackground": p["tab"],
        "statusBarItem.remoteForeground": black,
        "list.activeSelectionBackground": p["row"],
        "list.activeSelectionForeground": p["ink"],
        "list.inactiveSelectionBackground": p["row"] + "99",
        "list.hoverBackground": p["panel_light"],
        "list.highlightForeground": p["link"],
        "input.background": p["document"],
        "input.foreground": p["ink"],
        "input.border": p["shade"],
        "dropdown.background": p["panel"],
        "dropdown.border": p["edge"],
        "checkbox.background": "#ffffff" if mode == "light" else "#2c2c2c",
        "checkbox.border": "#606060" if mode == "light" else "#a8a8a8",
        "checkbox.foreground": "#0000d0" if mode == "light" else "#8fb8ff",
        "button.background": p["panel"],
        "button.foreground": p["ink"],
        "button.hoverBackground": p["panel_light"],
        "button.border": p["edge"],
        "button.secondaryBackground": p["panel_dark"],
        "button.secondaryForeground": p["ink"],
        "quickInput.background": p["panel"],
        "quickInputList.focusBackground": p["row"],
        "quickInputList.focusForeground": p["ink"],
        "menu.background": p["panel"],
        "menu.foreground": p["ink"],
        "menu.border": p["edge"],
        "menu.selectionBackground": p["row"],
        "menu.selectionForeground": p["ink"],
        "notifications.background": p["panel"],
        "notifications.border": p["edge"],
        "scrollbarSlider.background": p["faint"] + "66",
        "scrollbarSlider.hoverBackground": p["faint"] + "99",
        "scrollbarSlider.activeBackground": p["faint"] + "cc",
        "terminal.background": p["document"],
        "terminal.foreground": p["ink"],
    }
    names = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]
    for i, name in enumerate(names):
        colors[f"terminal.ansi{name}"] = p["ansi"][i]
        colors[f"terminal.ansiBright{name}"] = p["ansi"][i + 8]

    def token(scope, colour, style=None):
        settings = {"foreground": colour} if colour else {}
        if style:
            settings["fontStyle"] = style
        return {"scope": scope, "settings": settings}

    tokens = [
        token(["comment", "punctuation.definition.comment"], p["faint"], "italic"),
        token(["string", "punctuation.definition.string"], p["green"]),
        token(["constant.numeric", "constant.language", "constant.character"], p["orange"]),
        token(["keyword", "storage", "storage.type", "storage.modifier"], p["link"], "bold"),
        token(["keyword.operator", "punctuation"], p["muted"]),
        token(["entity.name.function", "support.function"], p["purple"]),
        token(["entity.name.type", "entity.name.class", "support.type", "support.class"], p["cyan"]),
        token(["variable"], p["ink"]),
        token(["entity.name.tag"], p["blue"], "bold"),
        token(["entity.other.attribute-name"], p["yellow"]),
        token(["markup.heading", "entity.name.section"], p["blue"], "bold"),
        token(["markup.bold"], None, "bold"),
        token(["markup.italic"], None, "italic"),
        token(["markup.quote"], p["muted"]),
        token(["markup.inline.raw", "markup.fenced_code"], p["cyan"]),
        token(["markup.underline.link"], p["link"]),
        token(["markup.inserted"], p["green"]),
        token(["markup.deleted"], p["red"]),
        token(["markup.changed"], p["orange"]),
        token(["invalid"], p["red"]),
    ]
    return {
        "name": p["name"],
        "type": "light" if mode == "light" else "dark",
        "semanticHighlighting": True,
        "colors": {key: value for key, value in colors.items() if value},
        "tokenColors": tokens,
    }


def build_vscode():
    base = ROOT / "vscode"
    (base / "themes").mkdir(parents=True, exist_ok=True)
    for mode in PALETTE:
        target = base / "themes" / f"beos-{mode}-color-theme.json"
        target.write_text(json.dumps(vscode_theme(mode), indent=2) + "\n")

    package = json.loads((base / "package.json").read_text())
    manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011">
  <Metadata>
    <Identity Language="en-US" Id="{package['name']}" Version="{package['version']}" Publisher="{package['publisher']}"/>
    <DisplayName>{package['displayName']}</DisplayName>
    <Description>{package['description']}</Description>
  </Metadata>
  <Installation><InstallationTarget Id="Microsoft.VisualStudio.Code"/></Installation>
  <Assets><Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json"/></Assets>
</PackageManifest>
"""
    types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="json" ContentType="application/json"/>
  <Default Extension="vsixmanifest" ContentType="text/xml"/>
</Types>
"""
    (ROOT / "dist").mkdir(exist_ok=True)
    with zipfile.ZipFile(ROOT / "dist" / "beos-theme.vsix", "w", zipfile.ZIP_DEFLATED) as vsix:
        vsix.writestr("[Content_Types].xml", types)
        vsix.writestr("extension.vsixmanifest", manifest)
        for file in [base / "package.json", *sorted((base / "themes").glob("*.json"))]:
            vsix.write(file, f"extension/{file.relative_to(base)}")


if __name__ == "__main__":
    build_iterm()
    build_vscode()
    print("Built the iTerm2 and VS Code themes.")
