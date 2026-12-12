# OPERATION ANNOY HER 4.0 💗 — for Menu, from Visura

A personalized interactive prank/love site (single `index.html`, vanilla JS, no backend).

Live: https://visura-algo.github.io/operation-annoy-her/

## Screens
1. **HEY MENU!!** welcome.
2. **MENU, DO YOU LOVE ME?** — YES works; NO dodges (mouse + touch, always on-screen, mercy rule after 9 dodges).
3. **Girlfriend Authentication** — fake scan incl. “Scanning Menu's boyfriend tolerance…”.
4. **Relationship Quiz (7 questions)** — 5 multiple-choice + 2 open text questions
   (favourite memory / what to do next). Answers are stored **only in the session** (in-memory
   JS object, never uploaded). Progress bar + final score.
4b. **HOW WELL DO YOU KNOW VISURA? 💗** — separate 5-question quiz (favourite colour = Black,
   dream car = Koenigsegg, dream bike = Kawasaki Ninja H2R, favourite food = Menu ❤️,
   favourite hobby = Irritating Menu 😂). Options shuffled, instant feedback, score + full review.
5. **Answer summary + sharing** — “SEND MY ANSWERS TO VISURA 💌” opens a confirmation dialog
   explaining nothing is sent yet. The summary includes **both** quizzes and both scores.
   From there Menu can use the native share sheet, WhatsApp (`wa.me` link), or copy-to-clipboard.
   Cancel = nothing happens. No tracking, no accounts.
6. **Love letter** — animated envelope, 7 sections from Visura to Menu.
7. **YOU SURVIVED OPERATION ANNOY HER!** — confetti, view/send answers, play again.

## ✏️ Personalize it
All names/text live in the `PERSONAL` constant at the top of the `<script>` in `index.html`
(`herName`, `hisName`, `letterSections`, song file, initial volume).

## 🎶 The song (one step for Visura)
Drop the song you have permission to use at:

```
assets/music/sobana.mp3
```

Intended song: “Sobana (සොබනා)” — Ridma Weerawardena. Only use a legally obtained file
you have permission to use (don't download/extract it from YouTube).

Until the file exists the player shows a graceful “Our song will play here soon 💗” state.
The site attempts autoplay on load. Browsers that permit it play immediately; browsers that
block sound-autoplay show a full-screen gate — “HEY MENU!! 💗 / Tap anywhere to enter ❤️” —
and Sobana starts on that first tap (autoplay with sound is never guaranteed; browser policy decides).
One single `<audio>` element plays across all screens (never restarts on navigation),
with a floating player: play/pause + volume slider (starts at 35%).

## Privacy
Quiz answers never leave the device except through Menu's own confirmed share/copy action.
No analytics, no tracking, no passwords/personal data collected.

Run locally: open `index.html`, or `python -m http.server 8000`.

Deployed via GitHub Pages from the `main` branch root.
