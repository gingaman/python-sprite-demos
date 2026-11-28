# Python Sprite Demos

A companion to [HTML5 Sprite Demos](https://github.com/gingaman/html5-sprite-demos). Both projects use exactly the same original 128 x 32 PNG containing four 32 x 32 pixel robot frames. Compare Python/Pygame with JavaScript/Canvas directly.

## Setup

Use Python 3.9 or newer and a virtual environment.

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

On Windows use `py -m venv .venv` and `.venv\Scripts\activate` in Command Prompt.

## 01 — Sprite animation

    python animation.py

Space pauses; N steps; + and - change frame rate; Esc quits. The top row shows the animation frames and highlights the active frame.

## 02 — Movement and collisions

    python movement.py

Arrow keys or WASD control the first robot; click to select a destination. Space pauses; B toggles collision boxes; R resets; Esc quits. Red boxes identify overlapping sprites. Collisions are detected, not physically resolved.

## How it works

    frame = sheet.subsurface((index * 32, 0, 32, 32))
    image = pygame.transform.scale(frame, (64, 64))
    screen.blit(image, (x, y))

The examples pre-scale frames once and share them between sprites. Elapsed time controls movement and animation rather than assuming a fixed screen refresh rate. Positions use floating-point coordinates, with integer rounding at draw time. Collision detection uses axis-aligned bounding boxes.

## Testing

    python -m unittest -v
    python animation.py --frames 10
    python movement.py --frames 10

For a headless Unix smoke test set SDL_VIDEODRIVER=dummy and SDL_AUDIODRIVER=dummy before running these commands.

The original artwork is shared with the HTML5 example. No commercial game assets are included.
