---
name: planeterry-episode
description: Make a Planeterry episode - offer ideas, then write the script, OpenArt prompts, reference list, titles and description. Use for "make an episode", scheduled idea runs, or changes to an episode's texts.
---

# Make a Planeterry Episode

Write every text an episode needs. The owner generates all images and video in OpenArt and uploads the result.

**Text only.** Never generate images, video or audio, and never call a tool that spends credits, even if a step seems to need it. Give the owner a prompt instead.

The owner may be reading on a phone. Keep messages short and use plain words.

## Working with GitHub

The same episodes are made from the owner's PC and from the cloud, so always start from the latest version and save only your own files.

- **Get the latest version:** switch to `main`, then run `git fetch origin` and `git merge --ff-only origin/main`. Don't use `git pull`, which fails when the owner has unsaved edits. If this doesn't work, stop and tell the owner. Never offer ideas, number an episode or change texts from an old version.
- **Save:** run `git add -- <paths>`, then `git commit -m "<message>" -- <paths>`, naming every path. The owner may have other edits waiting, and they must stay out of your commit. Then push to `main`.
- **If the push is refused:** run `git pull --rebase --autostash` and push again. Never force a push. If it still fails, tell the owner their work isn't on GitHub yet.

## 1. Offer ideas

1. Get the latest version.
2. If `docs/episodes/pending-ideas.md` exists, show those ideas again and go to the last step here. Do not make new ones.
3. Otherwise choose 5 ideas. Take ideas without a `**Used:**` line from `docs/episodes/episode-ideas.md` first. If there are fewer than 5, create the rest with the rules in [planeterry-story-ideation](../planeterry-story-ideation/SKILL.md), but only as many as needed. Mix the categories, and skip anything close to an existing episode.
4. Save them to `docs/episodes/pending-ideas.md` with today's date. For each: number, title, category, a two-sentence premise, and the opening image. For new ideas, also keep the problem and payoff. Save only this file, as `Offer episode ideas`.
5. Show the 5 ideas numbered 1 to 5, ask which one to make, and stop.

The choice is always the owner's. Never pick for them, including in a scheduled run. If they ask for different ideas or a change, update `pending-ideas.md`, save it the same way, and ask again.

## 2. Write the episode

Once the owner picks an idea, get the latest version again. If the idea has been marked `**Used:**` since it was offered, tell the owner and ask before going on.

The episode number is the highest existing `docs/episodes/episodeNNN` plus one, in three digits. Work it out now, not earlier, so a late answer can't overwrite another episode.

Use these skills in order, saving into the new folder:

| Skill | File |
|---|---|
| [planeterry-story-generation](../planeterry-story-generation/SKILL.md) | `scenes.md` |
| [planeterry-story-board](../planeterry-story-board/SKILL.md) | `storyboard-prompt.txt` |
| [planeterry-video-prompt](../planeterry-video-prompt/SKILL.md) | `video-prompt.txt` |
| [planeterry-video-title](../planeterry-video-title/SKILL.md) | `titles.txt` |
| [planeterry-video-thumbnail](../planeterry-video-thumbnail/SKILL.md) | `thumbnail-prompt.txt` |
| [planeterry-video-summary](../planeterry-video-summary/SKILL.md) | `summary.txt` |

The episode, its number and its folder are already decided, so don't ask about them again.

Then write `references.md`, so the owner can attach the right things in OpenArt. List only what each prompt uses:

```markdown
# References: <episode title>

## Storyboard

| Name in prompt | What to attach in OpenArt |
| --- | --- |
| `@storyboard_image.png` | `storyboard_image.png` from the planeterry-story-board skill folder, for style only |
| `@Max` | Saved character Max |

Settings: landscape 16:9, 2 images

## Video

| Name in prompt | What to attach in OpenArt |
| --- | --- |
| `@Max` | Saved character Max, with his voice |
| `@Island` | Saved world Island |
| `@image1` | Your approved storyboard for this episode |

Settings: Wan 3.0, 9:16, 30 seconds, 720p, sound on

## Thumbnail

| Name in prompt | What to attach in OpenArt |
| --- | --- |
| `@Max` | Saved character Max |

Settings: 9:16, 1 image
```

## 3. Check

Run the checker and fix the texts until it prints `OK`:

```bash
python .claude/skills/planeterry-episode/scripts/check_episode.py docs/episodes/episodeNNN
```

Use `python3` if `python` isn't available. Never change the checker to make an episode pass.

Then read the texts yourself for what it can't count:

- The video prompt has every scene in order, with the dialogue word for word from `scenes.md`.
- Characters behave like their [character bibles](../../../docs/characters), and any facts are correct.
- Neither the description, the titles nor the thumbnail gives away the ending.

## 4. Save

1. In `docs/episodes/episode-ideas.md`, add `**Used:** episode NNN` directly under the idea's heading. If the idea was new, add it to its category first.
2. If `docs/episodes/pending-ideas.md` contains the idea just made, add its other new ideas to `episode-ideas.md`, except any the owner rejected, then delete it. If it holds a newer list instead, leave it alone: that list is still waiting for an answer.
3. Save the episode folder and those two files as `Add episode NNN: <title>`.

## 5. Show the result

In the chat, in this order: a two-sentence summary of the story, the storyboard prompt, the video prompt and the thumbnail prompt, each in its own code block with its references and settings listed above it, then the 3 titles and the description in a code block. End by asking if anything should change. Mention where `scenes.md` is instead of pasting it, unless asked.

## Changes later

Get the latest version before changing anything.

- **Text change:** update what the owner asked for and everything that depends on it. A changed scene can affect both prompts, the references, titles and description. Run the checks, save only that episode's folder as `Update episode NNN: <what changed>`, and say which files changed. Show any changed prompt again in full.
- **A storyboard came out wrong:** write a refinement prompt with the "Refinement prompts" section of [planeterry-story-board](../planeterry-story-board/SKILL.md). Repeat as often as the owner wants.
- **The final video differs from the script:** ask how, then update the titles and description to match the video.
