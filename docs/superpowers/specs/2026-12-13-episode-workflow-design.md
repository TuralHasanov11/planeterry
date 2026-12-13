# Planeterry episode workflow: design

Status: approved by the owner on 13 December 2026.

## Why

Publish two Planeterry Shorts a week with less manual work, while the owner keeps full control of images and video. Claude writes everything that is text. The owner generates every image and video in OpenArt, so they can be sure each reference is chosen correctly.

## Goals

- A schedule, or "make an episode", takes an episode from idea to a complete set of texts ready to use in OpenArt, YouTube and Instagram.
- The owner makes one required decision: which idea to use.
- It works from the Claude mobile app while the PC is off.

## Not included

- Generating images or video, or spending any OpenArt credits.
- Checking, editing or exporting the video.
- Uploading to YouTube or Instagram, and their Made for Kids and AI-content settings.

## The flow

1. **Ideas.** Show 5 numbered ideas: unused ones from `docs/episodes/episode-ideas.md`, plus new ones that don't repeat existing episodes. Each has a title, a two-sentence premise and the opening image.
2. **★ The owner picks one.** They can also ask for more or change one.
3. **Writing.** Create every file below in one go, save them to GitHub, and show the prompts in the chat ready to copy.
4. **Changes, if wanted.** The owner replies in plain words. Claude updates that text and any other text it affects, and says which files changed.
5. **The owner generates the storyboard, video and thumbnail in OpenArt.**
   - **Refining a storyboard:** the owner describes the problem, and can attach the image. Claude writes a short refinement prompt to use with that image. Repeat as needed.
   - If the final storyboard or video differs from the script, the owner can say how, and Claude updates the remaining texts.

## What each episode gets

```
docs/episodes/episodeNNN/
  scenes.md               full script, scene by scene
  storyboard-prompt.txt   paste into OpenArt
  video-prompt.txt        paste into OpenArt: 9:16, 30 seconds
  thumbnail-prompt.txt    paste into OpenArt
  references.md           what to attach for each prompt
  titles.txt              3 options, one recommended
  summary.txt             description, ready to paste
```

- **References:** for each prompt, lists exactly which saved characters (Max, Luna, Robo), the Island world and which images to attach, and the name each has in the prompt. Only those the episode needs. It also lists the settings: model, 9:16, 30 seconds and resolution.
- **Video prompt:** under 3,200 characters, the limit in the existing skill.
- **Titles:** 3 options under 55 characters, each in a different style.
- **Description:** child-friendly, at most 150 words, does not give away the ending, and ends with the channel links from `README.md`.

## Schedule

A Claude cloud scheduled task shows the ideas every Wednesday and Sunday at 10:00, in the time zone of the owner's PC (Central European Time, adjusting for summer time). If the previous ideas are still waiting for an answer, they are shown again instead of new ones.

Setup needed: the project pushed to GitHub, and the scheduled task allowed to save new episode files to the main branch.

## Approaches considered

- **A. One skill in Claude Code that runs the existing Planeterry skills, started by a schedule (chosen).** Least to build; feedback is in plain words.
- **B. A standalone program with its own page.** Much more to build and maintain, with separate AI access to pay for.
- **C. Claude also generates images and video in OpenArt.** Dropped by the owner, who wants direct control of references.

## Build order

1. The "make an episode" skill, with the existing skills brought in line with the file names and rules above.
2. One episode made together on the PC.
3. A scheduled run tested from the phone: pick an idea, ask for a change, copy a prompt.
4. The Wednesday and Sunday schedule turned on.

## Not yet proven

- Replying to a scheduled run from the mobile app. The docs suggest it works but don't say so directly.
- Phone notifications when ideas are ready. The fixed start time is the reminder.

## Calls made by Claude, for the owner to check

- Titles and description are written with the script, before the video exists.
- The thumbnail is delivered as a prompt, because it is an image.
- The existing skills disagree on file names and title length (55 or 70 characters). This design settles on the names above and 55.
- The separate episode page from the earlier version is dropped. The texts are in the chat and on GitHub.
- Existing episode folders are left as they are.
