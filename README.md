# Good Morning, I'm Sorry 🌅 — an apology for Manika, from Visura

A completely reworked version of the old Operation Annoy Her site:
a soft dawn-sunrise apology experience (single `index.html`, vanilla JS, no backend).

Live: https://visura-algo.github.io/operation-annoy-her/

## What's on the page

1. **Sunrise hero** — animated dawn ("Good Morning, Manika ❤️") with replay/skip,
   today's date, and a button to jump to the apology.
2. **The apology letter** — tap-to-open envelope; lines reveal one per NEXT tap
   (or all at once). Sincere and generic on purpose — edit the words in `PERSONAL`.
3. **What I promise you** — three tappable promise cards (listen first / do better /
   respect her pace).
3b. **You make ordinary days special** — a tap-through "reasons you're special" deck,
   three open-when notes (wake up sad / miss me / need a smile), and gentle
   "today you are allowed to…" permission cards she can tick off.
4. **A little good-morning wish** — random gentle morning wish generator.
4b. **Cute games** — catch-the-hearts mini-game (each heart hides a compliment),
   a fill-the-hug-meter button (feeds the hug count in her reply), and a
   pick-your-own sorry coupon (hug / snack / listening session / slow call).
4c. **More games** — 🎮 Arcade: Memory Match (6 pairs, moves counted), Sun Tap
   Sprint (tap the moving sun 10×, timed), Pick-a-Door Surprise. 🌿 Cozy:
   Would-You-Rather (Morning Edition), Compliment Builder, Pick Today's Colour.
   All results feed the final WhatsApp summary.
5. **"Can we start today again?"** — two fully respected choices:
   *Let's talk* 🤍 or *I need a little time* 🌿 (no trick buttons), plus a hug counter.
6. **Final page — send everything to Visura** — after the closing, a summary page
   gathers *everything* she did (choice, letter progress, sealed promises, reasons
   viewed, notes opened, permissions ticked, morning wish, hearts + compliments
   caught, hugs, coupon) into one message. "Send" opens WhatsApp addressed
   straight to `PERSONAL.whatsappNumber` with the message pre-filled — she just
   presses Send (WhatsApp requires that final tap; pages can't send silently).
   Copy button included. Nothing is sent unless she presses the button herself.

## ✏️ Personalize it

Everything personal is in the `PERSONAL` constant at the top of the `<script>`
in `index.html`: `herName` ("Manika", sunrise greeting), `herShort` ("Menu",
elsewhere), `hisName`, `whatsappNumber` (digits only, with country code — the final
page's WhatsApp link goes straight to it), `letterLines` (the apology — make it
specifically yours), `promises`, `wishes`, `specialReasons`, `openWhen`,
`allowedToday`, `compliments`, `coupons`, song file, and initial volume.

## 🎶 The song

**Adariyee** — `assets/music/adariyee.mp3`, quiet by default (30%), starts only
on her tap. Only use legally obtained files you have permission to use.
If the file is missing, the player shows a graceful "taking a nap 💤" state.

## Privacy

Her reply choice never leaves the device except through her own confirmed
share/copy action. No analytics, no tracking, no accounts.

Run locally: open `index.html`, or `python -m http.server 8000` in this folder.
Deployed via GitHub Pages from the `main` branch root.
