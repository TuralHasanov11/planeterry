# Episode Workflow Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** A "make an episode" skill that offers ideas, then writes every text an episode needs, started by a schedule every Wednesday and Sunday.

**Architecture:** One new skill, `planeterry-episode`, runs the existing Planeterry skills in order. A small checker script enforces the rules that can be counted (lengths, links, timings, reference names). A cloud scheduled task starts the skill and saves to `main` on GitHub.

**Tech Stack:** Claude Code skills (Markdown), Python 3 standard library with `unittest`, Claude cloud scheduled tasks.

**Spec:** `docs/superpowers/specs/2026-12-13-episode-workflow-design.md`

## Global Constraints

- Never call an OpenArt generation tool or any other tool that spends credits.
- Episode folder: `docs/episodes/episodeNNN/`, three digits, highest existing number plus one.
- Files: `scenes.md`, `storyboard-prompt.txt`, `video-prompt.txt`, `thumbnail-prompt.txt`, `references.md`, `titles.txt`, `summary.txt`.
- Video prompt: under 3,200 characters, 9:16, 30 seconds.
- Titles: exactly 3, each under 55 characters, in different styles, one recommended with a reason.
- Description: at most 150 words including links, does not give away the ending, ends with the YouTube and Instagram links from `README.md`.
- OpenArt reference names: `@Max`, `@Luna`, `@Robo`, `@Island`, `@image1`.
- Existing episode folders are not changed.
- Leave the owner's uncommitted edits to episode 1, 2 and 6 descriptions out of every commit. Commit by path.

## Review Focus

- A prompt uses `@Robo` but `references.md` doesn't list it: the checker reports it (Task 1).
- Curly quotes, `–` and emoji on Windows: files are read as UTF-8 and lengths count characters (Task 1).
- Scene times leave a gap, overlap, or don't end at 30: the checker reports it (Task 1).
- A scheduled run starts while ideas are still unanswered: the same ideas are shown again (Task 3).
- The owner replies days later, after another episode was added: the number is worked out again after pulling, so nothing is overwritten (Task 3).

---

### Task 1: Episode checker

**Files:**
- Create: `.claude/skills/planeterry-episode/scripts/check_episode.py`
- Test: `.claude/skills/planeterry-episode/scripts/test_check_episode.py`

**Interfaces:**
- Produces: `check_episode(folder: Path, readme: Path) -> list[str]`, one plain-language problem per item, empty when all is well.
- Produces: command `python check_episode.py <episode folder>`. Finds `README.md` at the repository root, prints problems or `OK`, exits 1 or 0.

- [ ] **Step 1: Create the branch** `episode-workflow` from `main`.

- [ ] **Step 2: Write the failing tests.** A `make_episode(**overrides)` helper writes a valid episode and README to a temporary folder; `None` leaves a file out. Each test asserts the listed result:

| Test | Change to the valid episode | Expected |
|---|---|---|
| `test_valid_episode` | none | `[]` |
| `test_missing_file` | no `titles.txt` | one problem containing `titles.txt` |
| `test_video_prompt_length` | 3,199 / 3,200 characters | `[]` / one problem containing `3200` |
| `test_video_prompt_format` | no `9:16` / no `30-second` | one problem naming the missing text |
| `test_title_length` | a 54 / 55 character title | `[]` / one problem |
| `test_title_count` | 2 titles | one problem |
| `test_recommended_title` | no `Recommended:` line | one problem |
| `test_summary_words` | 150 / 151 words | `[]` / one problem |
| `test_summary_links` | Instagram link missing | one problem containing the link |
| `test_unlisted_reference` | `@Robo` only in the video prompt | one problem containing `@Robo` |
| `test_reference_punctuation` | prompts use `@Max's`, `@Luna.`, `@image1,` | `[]` |
| `test_scene_times` | gap 10→12 / overlap / ends at 28 | one problem each |
| `test_unicode` | curly quotes, `–` and an emoji in every file | `[]` |

- [ ] **Step 3: Run and see them fail.** `python -m unittest discover -s .claude/skills/planeterry-episode/scripts -v`. Expected: import error for `check_episode`.

- [ ] **Step 4: Implement `check_episode`.** Formats it relies on:
  - `titles.txt`: lines `1. Title`, `2. Title`, `3. Title`, then `Recommended: 2 - reason`.
  - Scene headings: `## Scene 1 — Name (0–5 seconds)`, with `–` or `-`. The first starts at 0, each starts where the last ended, the last ends at 30.
  - Reference names: `@` followed by letters, digits, `_`, or a dot with a letter after it, so `@storyboard_image.png` is one name and `@Luna.` is `@Luna`. Checked in all three prompt files.
  - Links: the YouTube and Instagram addresses in `README.md`, compared without a trailing `/`.

- [ ] **Step 5: Run the tests.** Expected: all pass.

- [ ] **Step 6: Commit** both files: `Add episode checker`.

### Task 2: Bring the existing skills in line

**Files:**
- Modify: `SKILL.md` in `.claude/skills/planeterry-story-board/`, `planeterry-video-prompt/`, `planeterry-video-thumbnail/`, `planeterry-video-title/` and `planeterry-video-summary/`

**Interfaces:**
- Produces: each skill saves its text under the name and format in Global Constraints and Task 1.

- [ ] **Step 1: Storyboard.** Change the output name from `storyboard_prompt.txt` to `storyboard-prompt.txt`. Add a "Refinement prompts" section: given the owner's complaint about a generated storyboard, write a short prompt that refers to that storyboard as `@image1`, names the panel by position, says what to change, and says everything else stays the same. Show it in the chat; don't overwrite `storyboard-prompt.txt`.
- [ ] **Step 2: Video prompt.** Name the output `video-prompt.txt`. For OpenArt, use the five reference names in Global Constraints, with the approved storyboard as `@image1`.
- [ ] **Step 3: Thumbnail.** Change it from generating an image to writing `thumbnail-prompt.txt`: vertical 9:16, matches the recommended title, uses `@Max`, `@Luna`, `@Robo` as needed, one clear focal moment, does not reveal the ending. Keep the existing brand guidance and fix the description line to match.
- [ ] **Step 4: Titles.** Replace "about 70 characters or less" with "under 55 characters". Add the three-styles rule and the `titles.txt` format from Task 1.
- [ ] **Step 5: Description.** Take links from `README.md`, count them within the 150 words, and don't give away the ending.
- [ ] **Step 6: Check.** Search the five files for `storyboard_prompt.txt`, `70 characters` and `tiktok`. Expected: no matches.
- [ ] **Step 7: Commit** the five files: `Align Planeterry skills with the episode workflow`.

### Task 3: The "make an episode" skill

**Files:**
- Create: `.claude/skills/planeterry-episode/SKILL.md`

**Interfaces:**
- Consumes: the checker command (Task 1), the aligned skills (Task 2).
- Produces: `docs/episodes/pending-ideas.md`, which holds the 5 offered ideas and the date, and exists only while an answer is awaited.

- [ ] **Step 1: Write the skill.** Description: `Make a Planeterry episode: offer ideas, then write the script, OpenArt prompts, reference list, titles and description. Use for "make an episode", scheduled idea runs, or changes to an episode's texts.` It covers, in order:
  1. **Ideas.** Pull the latest `main`. If `pending-ideas.md` exists, show those ideas again and stop. Otherwise choose 5: unused ones from `episode-ideas.md` first, then new ones using `planeterry-story-ideation` rules. Number them 1 to 5 with title, two-sentence premise and opening image. Save and push `pending-ideas.md`, then stop and wait.
  2. **Pick.** The owner answers with a number, a change, or a request for more. Never pick for them.
  3. **Write.** Pull again, then work out the episode number. Use the story, storyboard, video prompt, title, thumbnail and description skills in that order, then write `references.md`.
  4. **Check.** Run the checker and fix the texts until it prints `OK`. Then read the prompts against `scenes.md` for dialogue, order, and characters.
  5. **Save.** Add `**Used:** episode NNN` under the idea in `episode-ideas.md` (add the idea if it was new), delete `pending-ideas.md`, commit only these files and the episode folder as `Add episode NNN: <title>`, and push to `main`. If the push is refused, pull and try again; never force it.
  6. **Show.** In the chat: the premise, the references list, each prompt in its own code block, the titles and the description.
  7. **Changes.** Update the requested text and whatever depends on it, run the checker, save as in 5, and name the changed files. Storyboard complaints get a refinement prompt (Task 2).
- [ ] **Step 2: Fix the `references.md` format** in the skill. One section per prompt (Storyboard, Video, Thumbnail), each with a table `Name in prompt | What to attach in OpenArt` and a settings line. Video settings: `Wan 3.0, 9:16, 30 seconds, 720p, sound on`. Video's `@image1` is the approved storyboard. List only what that prompt uses.
- [ ] **Step 3: Mark used ideas.** In `episode-ideas.md`, add `**Used:** episode 006` to "The Moon's Missing Slice" and `**Used:** episode 007` to "The Shell Hotel". Compare the remaining ideas with episodes 1 to 5 and mark any that were made.
- [ ] **Step 4: Commit** the skill and `episode-ideas.md`: `Add make-an-episode skill`.

### Task 4: One episode with the owner

- [ ] **Step 1:** With the owner's yes, merge `episode-workflow` into `main` and push. This also pushes the two earlier commits not yet on GitHub.
- [ ] **Step 2:** Run the skill. Expected: 5 ideas, then it waits.
- [ ] **Step 3:** Run it again before answering. Expected: the same 5 ideas.
- [ ] **Step 4:** The owner picks one. Expected: seven files in `episode008`, checker prints `OK`, `pending-ideas.md` gone, pushed to `main`.
- [ ] **Step 5:** The owner asks for one change and uses the prompts in OpenArt. Adjust the skills from what they report, and commit.

### Task 5: Schedule and phone test

- [ ] **Step 1:** With the `schedule` skill, create a cloud task on this repository: Wednesday and Sunday at 10:00 Central European Time. If schedules are set in UTC, tell the owner how summer time is handled. Prompt: `Use the planeterry-episode skill to offer episode ideas. Save pending-ideas.md directly to main. Wait for the owner to choose. After they choose, finish the episode and save it directly to main. Never generate images or video.` Leave the OpenArt connector out if the setup allows it.
- [ ] **Step 2:** Start it once by hand. The owner opens it in the Claude mobile app, picks an idea, asks for a change and copies a prompt. Expected: the episode is on `main`.
- [ ] **Step 3:** Ask the owner whether a notification arrived. If replying from the phone doesn't work, pause the schedule and bring the options back to them.
- [ ] **Step 4:** Confirm the next run date with the owner and leave the schedule on.
