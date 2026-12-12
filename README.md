# OPERATION ANNOY HER 4.0 💗 — for Menuji, from Visura

A personalized interactive prank/love site (single `index.html`, vanilla JS, no backend).

Live: https://visura-algo.github.io/operation-annoy-her/

## Screens
1. **HEY MENUJI!!** welcome.
2. **MENUJI, DO YOU LOVE ME?** — YES works; NO dodges (mouse + touch, always on-screen, mercy rule after 9 dodges).
3. **Girlfriend Authentication** — fake scan incl. “Scanning Menuji's boyfriend tolerance…”.
4. **Relationship Quiz (7 questions)** — 5 multiple-choice + 2 open text questions
   (favourite memory / what to do next). Answers are stored **only in the session** (in-memory
   JS object, never uploaded). Progress bar + final score.
5. **Answer summary + sharing** — “SEND MY ANSWERS TO VISURA 💌” opens a confirmation dialog
   explaining nothing is sent yet. From there Menuji can use the native share sheet, WhatsApp
   (`wa.me` link), or copy-to-clipboard. Cancel = nothing happens. No tracking, no accounts.
6. **Love letter** — animated envelope, 7 sections from Visura to Menuji.
7. **YOU SURVIVED OPERATION ANNOY HER!** — confetti, view/send answers, play again.

## ✏️ Personalize it
All names/text live in the `PERSONAL` constant at the top of the `<script>` in `index.html`
(`herName`, `hisName`, `letterSections`, song file, initial volume).

## 🎶 The song (one step for Visura)
Drop the song you have permission to use at:

```
assets/music/sinhala-love-song.mp3
```

Until the file exists the player shows a graceful “Our song will play here soon 💗” state.
The site attempts autoplay on load; browsers that block sound-autoplay show
“A little song for you, Menuji 🎶 — PLAY OUR SONG ❤️”, and music then starts on her first tap.
One single `<audio>` element plays across all screens (never restarts on navigation),
with a floating player: play/pause + volume slider (starts at 35%).

## Privacy
Quiz answers never leave the device except through Menuji's own confirmed share/copy action.
No analytics, no tracking, no passwords/personal data collected.

Run locally: open `index.html`, or `python -m http.server 8000`.

Deployed via GitHub Pages from the `main` branch root.
