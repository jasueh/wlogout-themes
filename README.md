# wlogout-themes

Themes for [wlogout](https://github.com/ArtsyMacaw/wlogout), made for the [KoolDots](https://github.com/LinuxBeginnings) Hyprland setup and its wlogout theme selector.

Each folder is a concept, with one or more ready-to-copy themes inside.

| Concept | Themes |
|---|---|
| [batman](batman/) | `batman-perfil`, `batman-sentado` |

[![batman-perfil](batman/capturas/perfil.jpg)](batman/)

## Install

```bash
git clone https://github.com/jasueh/wlogout-themes.git
cd wlogout-themes
cp -r batman/batman-perfil ~/.config/wlogout/themes/
~/.config/hypr/scripts/QsWlogoutTheme.sh apply batman-perfil
```

The theme also shows up in the KoolDots wlogout theme selector.

## Screen size

**For now these themes only fit 3440x1440 at scale 1.** Margins, buttons and icons are set in pixels, so on other screens the layout gets cropped or stretched. Support for 16:9 and other resolutions is planned.
