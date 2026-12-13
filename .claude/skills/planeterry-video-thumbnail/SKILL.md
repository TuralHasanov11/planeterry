---
name: planeterry-video-thumbnail
description: Write an image-generation prompt for a Planeterry video's YouTube thumbnail, for the user to run in OpenArt. Writes text only and never generates the image.
---
# Planeterry Thumbnail Prompt

Write one copy-ready prompt for a thumbnail that captures the episode, based on its `scenes.md` and the recommended title in `titles.txt`. It should stand out in search results and suggested video feeds, make viewers want to watch, and represent the video accurately. Refer to the [character bibles](../../../docs/characters), [business overview](../../../docs/business-overview.md), and [channel positioning](../../../docs/channel-positioning.md).

- Ask for one vertical 9:16 image in polished, colorful 3D children's animation style.
- Choose one focal moment that raises the same question as the recommended title. Do not reveal the ending.
- Use only the characters that moment needs, as `@Max`, `@Luna`, and `@Robo`. Do not describe their appearance again; their saved OpenArt references cover it.
- Give the main character a large, clear expression that reads on a phone, with a simple background and strong contrast.
- If text would help, ask for at most four short words in large, rounded letters, quoted exactly, and kept clear of faces and the image edges. Otherwise ask for no text.
- Exclude logos, watermarks, extra characters, clutter, and anything frightening or misleading.

Save only the prompt as `thumbnail-prompt.txt` in the episode's folder, `docs/episodes/episodeNNN/`. Do not generate the image.
