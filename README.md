# OPERATION ANNOY HER 8.0 — The Final Experience ❤️ for Menu, from Visura

A personalized interactive prank/love site (single `index.html`, vanilla JS, no backend).

Live: https://visura-algo.github.io/operation-annoy-her/

## Screens
Midnight rose-gold cinematic redesign with a bottom navigation bar
(Home · Our Little Questions · Choose Our Story · A Letter for You ·
The Little Us Generator · Little Surprises).

1. **HEY MENU.** — cinematic welcome with two entries:
   **GOOD MORNING, MANIKA ☀️** (animated sunrise greeting, skip/replay)
   and **ENTER OUR LITTLE WORLD ❤️** (loading screen → the YES/NO question).
2. **MENU, DO YOU LOVE ME?** — YES works; NO dodges (mouse + touch, always on-screen, mercy rule).
3. **Girlfriend Authentication** — fake scan incl. “Scanning Menu's boyfriend tolerance…”.
4. **THE LITTLE THINGS ABOUT US ❤️ (24 questions)** — Section A Everyday Connection (8),
   Section B Little Relationship Moments (8, incl. open text), Section C Imagine Us (8 scenarios).
   Back/next with saved answers restored, progress by section. Session-only storage; consent sharing.
5. **Answer summary + sharing** — “SEND MY ANSWERS TO VISURA 💌” opens a confirmation dialog
   explaining nothing is sent yet; summary includes the 24 answers (+ story choices if played).
   Native share / WhatsApp / copy-to-clipboard. Cancel = nothing happens. No tracking, no accounts.
   (The old “How Well Do You Know Visura?” quiz was removed in 8.0.)
6. **Choose Our Story** — branching texting/calls/date-planning story with multiple endings.
7. **The Little Us Generator** — random little-moment ideas (texting/calls/meeting/challenges)
   with favourites. **The Little Time Capsule** 🤫 — four “open when…” envelopes
   (messages editable via `PERSONAL.capsuleMessages` in `index.html`).
6. **Secret Surprise Corner** (from the finale) — Infinite Love Button with a love meter,
   The Potato Question 🥔, a Secret Boyfriend Scan, the Official Menu Certificate
   (Professional Visura Annoyer ❤️ — shareable/printable), and a hidden **Good Morning, Manika ❤️**
   animated sunrise greeting (replay + skip; that screen uses “Manika” exactly, Menu elsewhere).
   Plus occasional cute boyfriend notifications (dismissible, never while typing/reading)
   and several hidden easter eggs.
7. **Love letter** — animated envelope, 7 sections from Visura to Menu.
7. **YOU SURVIVED OPERATION ANNOY HER!** — confetti, view/send answers, play again.

## ✏️ Personalize it
All names/text live in the `PERSONAL` constant at the top of the `<script>` in `index.html`
(`herName`, `hisName`, `letterSections`, song file, initial volume).

## 🎶 The song
One song since 7.0 — **Adariyee** (artist Cozzy, per the file's own metadata):

```
assets/music/adariyee.mp3
```

Only use legally obtained files you have permission to use (don't download/extract them from YouTube).
One persistent `<audio>` element plays it across all screens (never restarts on navigation),
with a floating player: play/pause + volume slider (starts at 35%).

If the file is missing the player shows a graceful “taking a nap 💤” state.
The site attempts autoplay on load. Browsers that permit it play immediately; browsers that
block sound-autoplay show a full-screen gate — “HEY MENU!! 💗 / Tap anywhere to enter ❤️” —
and Adariyee starts on that first tap (autoplay with sound is never guaranteed; browser policy decides).
Also on the welcome screen: a **☀️ GOOD MORNING, MANIKA ❤️** button opening the animated
sunrise greeting independently of the main flow.

## Privacy
Quiz answers never leave the device except through Menu's own confirmed share/copy action.
No analytics, no tracking, no passwords/personal data collected.

Run locally: open `index.html`, or `python -m http.server 8000`.

Deployed via GitHub Pages from the `main` branch root.
