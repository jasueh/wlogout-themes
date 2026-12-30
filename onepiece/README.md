# One Piece

The Thousand Sunny at sunset, with Luffy sitting on the figurehead. The ship rides the waves, clouds and seagulls drift by, and the sun glitters on the water. The buttons are WANTED posters, each with its own animation on hover.

First version: ultrawide (3440x1440) only. 1080p, 1440p and 4K are not done yet.

## onepiece-sunny

[Watch the video](capturas/sunny.mp4).

![onepiece-sunny, ultrawide](capturas/sunny.jpg)

## Hover animations

| Button | Animation |
|---|---|
| Lock | the treasure chest closes |
| Reboot | the ship's wheel turns |
| Shutdown | the straw hat flies off the skull |
| Logout | the ship sails away |
| Suspend | the skull sleeps and blows a bubble |
| Hibernate | the snail hides in its shell |

## Notes

- The animated background uses CPU only while the menu is open: about 17% of one core, measured off-screen on the author's machine.
- `layout` runs the KoolDots scripts for Lock and Logout. On another setup, change those two actions.
- Font: JetBrains Mono, with Cantarell as fallback.

## Rebuilding the theme

Needs Python 3 with NumPy and Pillow, `rsvg-convert`, and the KoolDots `default` wlogout theme (its `layout` is copied).

```bash
cd scripts
python3 tema.py output-folder
```

`boceto.py` holds the scene, `iconos.py` and `logo.py` the posters, and `tema.py` the animation and the CSS.

---

Unofficial, non-commercial fan art. One Piece and its characters belong to Eiichiro Oda, Shueisha and Toei Animation.
