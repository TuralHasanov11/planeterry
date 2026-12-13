import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_episode import check_episode

YOUTUBE = "https://www.youtube.com/@Planeterrym"
INSTAGRAM = "https://www.instagram.com/planeterrym"
LINKS = f"YouTube: {YOUTUBE}\nInstagram: {INSTAGRAM}/\n"
README = f"# Planeterry\n[YouTube]({YOUTUBE})\n[Instagram]({INSTAGRAM}/)\n"
VIDEO = "Create a 30-second short in vertical 9:16. @Max waves at @image1."


def scenes(*times):
    return "# Title\n\n" + "\n".join(
        f"## Scene {n} — Name ({start}–{end} seconds)\n\nAction.\n"
        for n, (start, end) in enumerate(times, 1)
    )


def titles(*names, recommended="Recommended: 2 - it sounds like a mystery\n"):
    return "".join(f"{n}. {name}\n" for n, name in enumerate(names, 1)) + recommended


def references(storyboard="@storyboard_image.png @Max", video="@Max @image1", thumbnail="@Max"):
    return f"# References\n\n## Storyboard\n{storyboard}\n\n## Video\n{video}\n\n## Thumbnail\n{thumbnail}\n"


class CheckEpisodeTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def make_episode(self, **overrides):
        files = {
            "scenes.md": scenes((0, 5), (5, 10), (10, 30)),
            "storyboard-prompt.txt": "Six panels. Style of @storyboard_image.png. @Max waves.",
            "video-prompt.txt": VIDEO,
            "thumbnail-prompt.txt": "Vertical 9:16 thumbnail. @Max grins.",
            "references.md": references(),
            "titles.txt": titles("One?", "Two", "Three!"),
            "summary.txt": "Max waves.\n\n" + LINKS,
        }
        names = {name.split(".")[0].replace("-", "_"): name for name in files}
        for key, text in overrides.items():
            files[names[key]] = text
        self.folder = self.root / "docs" / "episodes" / "episode008"
        self.folder.mkdir(parents=True, exist_ok=True)
        self.readme = self.root / "README.md"
        self.readme.write_text(README, encoding="utf-8")
        for name, text in files.items():
            (self.folder / name).unlink(missing_ok=True)
            if text is not None:
                (self.folder / name).write_text(text, encoding="utf-8")

    def problems(self, **overrides):
        self.make_episode(**overrides)
        return check_episode(self.folder, self.readme)

    def assert_one(self, problems, text):
        self.assertEqual(len(problems), 1, problems)
        self.assertIn(text, problems[0])

    def test_valid_episode(self):
        self.assertEqual(self.problems(), [])

    def test_missing_file(self):
        self.assert_one(self.problems(titles=None), "titles.txt")

    def test_video_prompt_length(self):
        self.assertEqual(self.problems(video_prompt=(VIDEO + " ").ljust(3199, "x")), [])
        self.assert_one(self.problems(video_prompt=(VIDEO + " ").ljust(3200, "x")), "3200")

    def test_video_prompt_format(self):
        self.assert_one(self.problems(video_prompt=VIDEO.replace("9:16", "")), "9:16")
        self.assert_one(self.problems(video_prompt=VIDEO.replace("30-second", "")), "30-second")

    def test_title_length(self):
        self.assertEqual(self.problems(titles=titles("a" * 54, "Two", "Three")), [])
        self.assert_one(self.problems(titles=titles("a" * 55, "Two", "Three")), "55")

    def test_title_count(self):
        self.assert_one(self.problems(titles=titles("One", "Two")), "3 titles")

    def test_recommended_title(self):
        self.assert_one(self.problems(titles=titles("One", "Two", "Three", recommended="")), "Recommended")

    def test_summary_words(self):
        # The links block is 4 words.
        self.assertEqual(self.problems(summary="word " * 146 + "\n" + LINKS), [])
        self.assert_one(self.problems(summary="word " * 147 + "\n" + LINKS), "150")

    def test_summary_links(self):
        self.assert_one(self.problems(summary=f"Max waves. {YOUTUBE}"), INSTAGRAM)

    def test_unlisted_reference(self):
        self.assert_one(self.problems(video_prompt=VIDEO + " @Robo beeps."), "@Robo")

    def test_reference_listed_for_another_prompt(self):
        problems = self.problems(
            thumbnail_prompt="Vertical 9:16. @Max and @Luna grin.",
            references=references(video="@Max @Luna @image1"),
            video_prompt=VIDEO + " @Luna nods.",
        )
        self.assert_one(problems, "thumbnail-prompt.txt uses @Luna")

    def test_listed_reference_not_used(self):
        self.assert_one(self.problems(references=references(thumbnail="@Max @Robo")), "@Robo")

    def test_reference_punctuation(self):
        self.assertEqual(
            self.problems(
                video_prompt=VIDEO + " @Max's friend is @Luna. See @image1, then stop.",
                references=references(video="`@Max` `@Luna` `@image1`"),
            ),
            [],
        )

    def test_scene_times(self):
        self.assert_one(self.problems(scenes=scenes((0, 10), (12, 30))), "12")
        self.assert_one(self.problems(scenes=scenes((0, 10), (8, 30))), "8")
        self.assert_one(self.problems(scenes=scenes((0, 10), (10, 28))), "28")
        self.assert_one(self.problems(scenes=scenes((0, 20), (20, 10), (10, 30))), "scene 2")

    def test_unicode(self):
        extra = " “It’s here” – 🦀"
        self.assertEqual(
            self.problems(
                scenes=scenes((0, 30)) + extra,
                storyboard_prompt="@Max waves." + extra,
                video_prompt=VIDEO + extra,
                thumbnail_prompt="@Max grins." + extra,
                references=references(storyboard="@Max") + extra,
                titles=titles("🦀" * 54, "It’s “Two”", "Three – here"),
                summary="Max waves." + extra + "\n" + LINKS,
            ),
            [],
        )

    def test_command(self):
        (self.root / ".git").mkdir()
        self.make_episode()
        script = Path(__file__).with_name("check_episode.py")
        run = lambda: subprocess.run(
            [sys.executable, str(script), str(self.folder)], capture_output=True, encoding="utf-8"
        )
        good = run()
        self.assertEqual((good.returncode, good.stdout.strip()), (0, "OK"), good.stderr)
        (self.folder / "titles.txt").write_text(titles("🦀" * 55, "Two", "Three"), encoding="utf-8")
        bad = run()
        self.assertEqual(bad.returncode, 1, bad.stderr)
        self.assertIn("🦀", bad.stdout)


if __name__ == "__main__":
    unittest.main()
