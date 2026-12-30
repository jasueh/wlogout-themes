# Batman

Gotham at night: moving clouds, lightning, the Bat-Signal in the sky, and an animation for every button on hover.

Each theme has four folders: `-1080p`, `-1440p`, `-4k` and `-ultrawide`. See [Pick your size](../README.md#pick-your-size).

## batman-perfil

Batman in profile, crouched on the corner of a building. [Watch the video](capturas/perfil.mp4).

![batman-perfil, ultrawide](capturas/perfil.jpg)

![batman-perfil, 16:9](capturas/perfil-16x9.jpg)

## batman-sentado

Batman sitting on the ledge, with the gold lining of the cape hanging down.

![batman-sentado, ultrawide](capturas/sentado.jpg)

![batman-sentado, 16:9](capturas/sentado-16x9.jpg)

## Hover animations

| Button | Animation |
|---|---|
| Lock | the padlock closes |
| Reboot | the arrow spins around the bat |
| Shutdown | the bat flies away |
| Logout | the arrow stretches out |
| Suspend | a cloud covers the moon |
| Hibernate | the hanging bat opens its wings |

## Notes

- The animated background uses CPU only while the menu is open. Measured off-screen on the author's machine, as a share of one core: 10% at 1080p, 20% at 1440p, 25% ultrawide, 42% at 4K.
- `layout` runs the KoolDots scripts for Lock and Logout. On another setup, change those two actions.
- Font: JetBrains Mono, with Cantarell as fallback.

## Rebuilding the themes

Needs Python 3 with NumPy and Pillow, and `rsvg-convert`.

```bash
./scripts/todo.sh
```

`medidas.py` sets where Batman, the signal and the buttons go for each aspect ratio. `escalar.py` makes the 1080p and 4K versions from the 1440p one. `gen.py` and `anim.py` hold the base drawing and the icons. `foto.py` and `video.py` render a theme off-screen.

---

Unofficial, non-commercial fan art. Batman and the Bat-Signal are trademarks of DC Comics.
