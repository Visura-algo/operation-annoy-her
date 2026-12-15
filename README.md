# OPERATION ANNOY HER 10.0 — THE REMIX 😂❤️ for Menu, from Visura

> **10.0 is a full visual remix.** The 8.0/9.0 midnight-cinematic scrapbook is gone:
> 10.0 is a loud risograph zine — cream newsprint with dot-grid, black ink borders,
> hard offset shadows, chunky Archivo Black type, rotated sticker badges, hazard-stripe
> progress bars, and a different paper colour on every screen (angry = yellow,
> courtroom = tan, chaos = blue, future = starry ink-dark…). Same tested content and
> exact messages underneath; completely new skin, voice (“Pick Your Poison”, nav:
> Start · Quizzes · Story · Letter · Ideas · Extras) and snappy pop-in motion.

A personalized interactive prank/love site (single `index.html`, vanilla JS, no backend).

Live: https://visura-algo.github.io/operation-annoy-her/

## Screens (9.0)
Midnight-navy cinematic scrapbook: warm ivory, muted lavender and rose-gold,
with a bottom navigation bar (Home · Our Little Questions · Choose Our Story ·
A Letter for You · The Little Us Generator · Little Surprises) plus a
**Chaos Hub** reached from the welcome screen where every 9.0 experience lives.

1. **HEY MENU. ❤️** — "You weren't supposed to find this much nonsense in one
   website." Two entries: **GOOD MORNING, MANIKA ☀️** (animated sunrise greeting —
   skip / replay / read immediately / reduced-motion aware) and
   **ENTER THE CHAOS 😂** (loading screen → the Chaos Hub), plus an animated
   warning announcement. "Manika" appears only in that greeting; it's **Menu** everywhere else.
2. **The Angry Girlfriend Experience 😭** — "Visura has entered emergency boyfriend
   mode" → a 12-question Damage Control quiz (one per screen, progress, back/next,
   funny reactions, answer review, session-only, leave anytime).
3. **The Boyfriend Courtroom ⚖️** — *The People vs. Visura*: four charges, Menu as
   judge, four verdicts, replayable. Sentence: making Menu smile. Purely fictional.
4. **The Apology Generator 😂** — funny apologies on tap, plus a serious, editable
   apology that is never turned into a joke.
5. **The NO Button Prank** — "Do you want Visura to stop being annoying?" YES stays
   put; NO dodges (mercy rule after a few tries, reduced-motion alternative, never traps).
6. **The Random Chaos Machine 🎲** — "WHAT'S NEXT? 😂" endless non-repeating nonsense.
7. **Two Truths and a Wish 🤔** — two fictional possibilities + one real wish; guess the wish.
8. **A Message From Future Us 🌌** — 1 month / 6 months / 1 year timeline with editable,
   hopeful (never predictive) messages.
2. **MENU, DO YOU LOVE ME?** — YES works; NO dodges (mouse + touch, always on-screen, mercy rule).
3. **Girlfriend Authentication** — fake scan incl. “Scanning Menu's boyfriend tolerance…”.
4. **THE LITTLE THINGS ABOUT US ❤️ (24 questions)** — Section A Everyday Connection (8),
   Section B Little Relationship Moments (8, incl. open text), Section C Imagine Us (8 scenarios).
   Back/next with saved answers restored, progress by section. Session-only storage; consent sharing.
5. **Answer summary + sharing** — “SEND MY ANSWERS TO VISURA 💌” opens a confirmation dialog
   explaining nothing is sent yet; summary includes the 24 answers (+ story choices if played).
   Native share / WhatsApp / copy-to-clipboard. Cancel = nothing happens. No tracking, no accounts.
   Each of the three 8-question quizzes (Everyday Connection / Little Relationship Moments /
   Imagine Us) can also be started separately from the Chaos Hub.
6. **Choose Our Story** — branching texting/calls/date-planning story with multiple endings.
7. **The Little Us Generator** — activity ideas across Texting · Phone calls · Funny challenges ·
   Affordable dates · Next-meeting ideas · Small surprises, each with a why-it's-fun note and
   save-to-favourites. Realistic for two 17-year-olds who don't live together.
   **The Little Time Capsule** 🤫 — four “open when…” envelopes
   (messages editable via `PERSONAL.capsuleMessages` in `index.html`).
8. **Secret Surprise Corner** — Infinite Love Button with a love meter,
   The Potato Question 🥔, a Secret Boyfriend Scan, the Official Menu Certificate
   (Professional Visura Annoyer ❤️ — shareable/printable), and the
   **Good Morning, Manika ❤️** animated sunrise greeting.
   Plus occasional cute boyfriend notifications (dismissible, never while typing/reading)
   and several hidden easter eggs.
9. **Love letter** — animated envelope, editable sections from Visura to Menu.
10. **ONE LAST THING, MENU. ❤️** — the 9.0 finale (feelings-first message) with an
    “OKAY, ONE LAST SURPRISE 😂” heart shower + random cute message, replayable.
    Forgiveness is never required to reach the ending.

## ✏️ Personalize it
All names/text live in the `PERSONAL` constant at the top of the `<script>` in `index.html`
(`herName`, `hisName`, `letterSections`, `capsuleMessages`, `futureMessages`,
`seriousApology`, song file, initial volume). The 9.0 content also lives in clearly
labelled JS constants (`ANGRY_Q`, `APOLOGIES`, `CHAOS`, `TWO_TRUTHS`) — edit and replay freely.

## 🧪 Tests
```
python -m unittest discover -s tests -v
```
Static acceptance tests: quiz counts (12 + 8 + 8 + 8), exact Good Morning message,
single-song/Adariyee checks, no leftover references to the old song or old quiz,
and presence of every 9.0 section.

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
