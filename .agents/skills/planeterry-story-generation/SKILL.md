---
name: max-adventures-story-generation
description: Act as a professional animation storyboard artist. Generate scenes for the following story titled "[Story Title]"
---

For every scene return:

- Scene number
- Duration
- Character actions
- Facial expressions
- Camera angle
- Camera movement
- Environment
- Lighting
- Narration
- Sound effects

Maintain strict character consistency based on [character bibles](..\..\..\docs\characters).

Use the provided character reference descriptions for every scene.

I recommend generating scripts with approximately 60–75 spoken words for a 30-second video, then timing the narration rather than relying on word count alone.

Refer to [world building images](..\..\..\docs\world-building) for more insights about the world setting.

Store the results under  [/docs/episodes/episode{xxx}](..\..\..\docs\episodes\episode{xxx}) folder as scenes.md file, but ask me the number first if not provided. I would either tell you  create a new episode or update the existing episode.

Example episode story is provided under [example-scene.md](example-scene.md) for reference, and please follow the same format.
