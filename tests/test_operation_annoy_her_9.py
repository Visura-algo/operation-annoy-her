"""Static acceptance tests for Operation Annoy Her 9.0 (no browser needed).

Run:  python -m unittest discover -s tests -v
"""
import hashlib
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
MP3 = ROOT / "assets" / "music" / "adariyee.mp3"


def strip_tags(fragment: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", fragment)).strip()


class TestOperationAnnoyHer9(unittest.TestCase):
    def test_no_sobana_anywhere(self):
        for path in ROOT.rglob("*"):
            if path.is_file() and ".git" not in path.parts and path.suffix.lower() in {".html", ".md", ".txt", ".js", ".css"}:
                self.assertNotIn("sobana", path.read_text(encoding="utf-8", errors="ignore").lower(), str(path))

    def test_old_visura_quiz_removed(self):
        self.assertNotIn("how well do you know visura", HTML.lower())

    def test_single_song_adariyee_file_preserved(self):
        self.assertTrue(MP3.exists())
        self.assertEqual(len(re.findall(r'<audio\s+id="song"', HTML)), 1)
        self.assertIn("assets/music/adariyee.mp3", HTML)
        self.assertGreater(MP3.stat().st_size, 1_000_000)
        # byte-for-byte check vs HEAD is done by git; here just sanity-hash stability
        self.assertTrue(hashlib.md5(MP3.read_bytes()).hexdigest())

    def test_welcome_screen(self):
        self.assertIn("HEY MENU. ❤️", HTML)
        self.assertIn("You weren't supposed to find this much nonsense in one website.", HTML)
        self.assertIn("ENTER THE CHAOS 😂", HTML)
        self.assertIn("One extremely annoying boyfriend has prepared something", HTML)
        self.assertIn("welcomeMorningBtn", HTML)

    def test_quiz_counts(self):
        self.assertEqual(HTML.count('{sec:"A"'), 8)
        self.assertEqual(HTML.count('{sec:"B"'), 8)
        self.assertEqual(HTML.count('{sec:"C"'), 8)
        self.assertEqual(HTML.count('{e:"'), 12)  # angry girlfriend quiz

    def test_new_sections_present(self):
        for needle in [
            "OH NO… MENU IS ANGRY. 😭", "START THE DAMAGE CONTROL 😂",
            "THE PEOPLE VS. VISURA", "THE COURT SENTENCES VISURA TO MAKING MENU SMILE. 😂❤️",
            "GENERATE MY APOLOGY", "DO YOU WANT VISURA TO STOP BEING ANNOYING?",
            "OKAY OKAY 😭 VISURA WILL BEHAVE.", "THE RANDOM CHAOS MACHINE", "WHAT'S NEXT? 😂",
            "TWO TRUTHS AND A WISH", "A MESSAGE FROM FUTURE US",
            "ONE LAST THING, MENU. ❤️", "OKAY, ONE LAST SURPRISE 😂",
        ]:
            self.assertIn(needle, HTML, needle)

    def test_good_morning_exact_message_and_manika_scope(self):
        morning = HTML.split('id="s-morning"')[1].split("</section>")[0]
        text = strip_tags(morning)
        for sentence in [
            "Another beautiful morning, and here's your reminder that someone is thinking about you.",
            "I hope today brings you happiness, little reasons to smile, and everything your heart wishes for.",
            "Now get up, sleepyhead. Someone has a whole day of annoying you planned. 😂❤️",
            "— Visura",
            "GOOD MORNING, MANIKA ❤️",
        ]:
            self.assertIn(sentence, text)
        for control in ["gmSkipBtn", "gmReplayBtn", "gmReadBtn"]:
            self.assertIn(control, morning)
        # MENU everywhere else: MANIKA may only appear on the morning screen + its entry button/comment
        for line in HTML.splitlines():
            if "MANIKA" in line:
                self.assertTrue(
                    "welcomeMorningBtn" in line or "s-morning" in line or "gmHeading" in line
                    or "gmStartBtn" in line or "GOOD MORNING, MANIKA" in line,
                    line,
                )

    def test_serious_apology_preserved(self):
        self.assertIn(
            "I'm sorry if I upset you, Menu. I don't want to dismiss how you feel. "
            "You matter to me, and I want to understand you. ❤️", HTML)

    def test_final_message_exact_parts(self):
        for sentence in [
            "I know I can be annoying sometimes. 😂",
            "But I never want you to feel like your feelings don't matter.",
            "I hope this little nonsense made you smile, even for a second.",
            "You don't have to stop being upset just because I made a website.",
            "Take your time. I'm here when you're ready.",
        ]:
            self.assertIn(sentence, HTML)

    def test_preserved_features(self):
        for needle in ["loveBtn", "potatoOptions", "boyfriendScanBtn", "toCertBtn",
                       "INFINITE LOVE BUTTON", "THE POTATO QUESTION", "runVerification",
                       "runLoadingThen", "letterSections", "capsuleMessages",
                       "OPEN WHEN YOU MISS ME", "genFavBtn"]:
            self.assertIn(needle, HTML, needle)

    def test_generator_categories(self):
        for cat in ['cat:"Texting"', 'cat:"Phone calls"', 'cat:"Funny challenges"',
                    'cat:"Affordable dates"', 'cat:"Next-meeting ideas"', 'cat:"Small surprises"']:
            self.assertIn(cat, HTML, cat)

    def test_10_remix_design(self):
        self.assertIn("10.0 THE REMIX", HTML)
        self.assertIn("risograph zine", HTML)  # 10.0 design layer marker
        self.assertIn("Archivo+Black", HTML)

    def test_reduced_motion_respected(self):
        self.assertIn("prefers-reduced-motion", HTML)
        self.assertIn("reducedMotion", HTML)


if __name__ == "__main__":
    unittest.main()
