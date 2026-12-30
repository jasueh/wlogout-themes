# Batman

Gotham at night: moving clouds, lightning, the Bat-Signal in the sky, and an animation for every button on hover.

## batman-perfil

Batman in profile, crouched on the corner of a building. [Watch the video](capturas/perfil.mp4).

![batman-perfil](capturas/perfil.jpg)

## batman-sentado

Batman sitting on the ledge, with the gold lining of the cape hanging down.

![batman-sentado](capturas/sentado.jpg)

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

- Made for 3440x1440 at scale 1. See [Screen size](../README.md#screen-size).
- The animated background uses about 25% of one CPU core on the author's machine, only while the menu is open (measured off-screen).
- `layout` runs the KoolDots scripts for Lock and Logout. On another setup, change those two actions.
- Font: JetBrains Mono, with Cantarell as fallback.

## Rebuilding the background

Needs Python 3 with NumPy and Pillow, and `rsvg-convert`.

```bash
cd scripts
ESTILO=perfil python3 fondo.py "$PWD" ../batman-perfil
ESTILO=sentado python3 fondo.py "$PWD" ../batman-sentado
```

`gen.py` and `anim.py` hold the base drawing and the icons. `foto.py` and `video.py` render a theme off-screen.

---

Unofficial, non-commercial fan art. Batman and the Bat-Signal are trademarks of DC Comics.
