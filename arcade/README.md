# arcade

Draws the pixel art on my profile and on my GitHub Sponsors page. Python, standard library only, no image files: every sprite is a few lines of text in the source.

```sh
python arcade/draw.py            # the profile, into assets/arcade
python arcade/draw.py stars      # or just some of: stars langs still
python arcade/sponsors.py        # the Sponsors page, into assets/pixel
```

- `pixel.py` has the palette ([Sweetie 16](https://lospec.com/palette-list/sweetie-16)), two fonts and a grid that becomes SVG.
- `hero.py` is a raycaster. It walks one lap through the corridor, 16 pictures, and packs them into one PNG with a palette.
- `games.py` has one title screen per project, `screens.py` the rest.

A GitHub Action redraws whatever shows a star count every hour.
