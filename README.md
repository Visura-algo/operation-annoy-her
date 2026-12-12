# OPERATION ANNOY HER 💗

A cute, romantic, mildly annoying interactive prank website — built with a single
`index.html` file (HTML + CSS + vanilla JS, no backend, no build step).

## Screens
1. **Welcome** — “HEY YOUUU!! 💗” opening screen.
2. **The Impossible NO Button** — the NO button dodges mouse & touch (always kept on-screen, with a mercy rule after 9 dodges so it never traps the user).
3. **Girlfriend Authentication System** — fake scanning verification joke.
4. **The Love Examination** — 4-question funny quiz with progress bar, feedback and a score verdict.
5. **The Endless Love Letter** — animated envelope revealing 7 message stages (+ skip).
6. **Mission Completed** — confetti + hearts finale with restart.

Extras: floating hearts, heart bursts, canvas confetti, music toggle (OFF by default,
generated with WebAudio — no audio files), sound-effects toggle, restart button,
`prefers-reduced-motion` support, safe-area insets, mobile-first touch-friendly layout.

## Run locally
Just open `index.html` in any modern browser, or serve the folder:

```bash
python -m http.server 8000
# then visit http://localhost:8000
```

## Deploy (GitHub Pages)
This repo is deployed from the `main` branch root (`index.html` at repo root),
which works out of the box with GitHub Pages “Deploy from a branch”.

Live URL: https://visura-algo.github.io/operation-annoy-her/
