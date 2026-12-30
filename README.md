# wlogout-themes

Themes for [wlogout](https://github.com/ArtsyMacaw/wlogout), made for the [KoolDots](https://github.com/LinuxBeginnings) Hyprland setup and its wlogout theme selector.

Each folder is a concept, with one or more ready-to-copy themes inside.

| Concept | Themes | Sizes |
|---|---|---|
| [batman](batman/) | `batman-perfil`, `batman-sentado` | 1080p, 1440p, 4K, ultrawide |
| [onepiece](onepiece/) | `onepiece-sunny` | ultrawide (more sizes to come) |

[![batman-perfil](batman/capturas/perfil.jpg)](batman/)

[![onepiece-sunny](onepiece/capturas/sunny.jpg)](onepiece/)

## Pick your size

wlogout themes use fixed sizes, so each theme has one folder per screen size. Divide your resolution by your Hyprland scale and use the folder that matches:

| Resolution / scale | Folder ending |
|---|---|
| 1920x1080 | `-1080p` |
| 2560x1440 | `-1440p` |
| 3840x2160 | `-4k` |
| 3440x1440 | `-ultrawide` |

For example, a 4K monitor at scale 1.5 works as 2560x1440, so it uses `-1440p`. At scale 2 it uses `-1080p`.

**1920x1200:** use `-1080p`, and in its `.theme_flags` change `-T 772 -B 128` to `-T 872 -B 148`.

The themes were checked off-screen at each size, but not yet on real 16:9 monitors. Reports from other screens are welcome.

## Install

```bash
git clone --depth 1 https://github.com/jasueh/wlogout-themes.git
cd wlogout-themes
cp -r batman/batman-perfil-1440p ~/.config/wlogout/themes/
~/.config/hypr/scripts/QsWlogoutTheme.sh apply batman-perfil-1440p
```

Change `1440p` to your size, or the folder to another theme. The theme also shows up in the KoolDots wlogout theme selector.
