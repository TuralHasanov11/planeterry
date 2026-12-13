---
name: planeterry-video-prompt
description: Create model-neutral video-generation prompts from Planeterry scenes.
---
# Planeterry Video Prompt

Turn scenes created with the [Planeterry story-generation skill](../planeterry-story-generation/SKILL.md) into a clear, copy-ready prompt for a video-generation model. This skill translates the supplied story into video instructions; it does not invent or rewrite the story.

Refer to the [character bibles](../../../docs/characters), [world-building references](../../../docs/world-building), [business overview](../../../docs/business-overview.md), and [channel positioning](../../../docs/channel-positioning.md) when relevant. Treat the supplied scenes as the source of truth for plot, action, dialogue, setting, props, and scene order.

## Prompting principles

- Write for the requested video model when named, but keep the prompt model-neutral by default. Do not rely on unsupported model controls, syntax, or capabilities.
- Default to one complete 30-second Planeterry Short, using the supplied scene timings. If the user asks for individual clips, produce one self-contained prompt per scene instead.
- For a Short without a specified aspect ratio, assume vertical 9:16. Respect any user-specified duration, aspect ratio, platform, or output format.
- Map provided reference assets clearly by upload order and purpose when needed: for example, which image represents a character, storyboard, location, prop, first frame, or last frame. Use a platform's reference token syntax, such as `@filename`, only when the user identifies the platform or its syntax is known. Never imply an external model can access local files that were not uploaded.
- Use character reference images or configured character assets for appearance when they are available. Do not repeat long character descriptions unnecessarily. If no visual reference is available, include only the essential character traits needed to preserve identity, based on the character bibles.
- When a storyboard image is supplied, use it for the intended sequence and visual continuity. Do not assume it guarantees exact frame-by-frame results. Only call images first/last frames or strict keyframes when the user or platform supports that use.
- Keep each character recognizable across shots: preserve their established appearance, proportions, clothing, accessories, and voice identity when relevant. Maintain screen direction, spatial relationships, props, environment, and lighting unless the story explicitly changes them.

## Build the video prompt

Start with a short overall direction covering the output's style, mood, duration, aspect ratio, and any reference-asset mapping. Then translate each supplied scene into a chronological timeline:

- Use the supplied scene intervals where available. Make intervals continuous, with no gaps or overlaps, and ensure the timeline matches the total duration.
- For each interval, describe the visible action in a few clear, sequential beats. Prioritize what the characters do and how the action changes; do not overload a short segment with too many movements.
- Specify shot size, angle, and camera movement only when they help tell the story. Keep camera instructions physically coherent and avoid changing shots or movements without a clear reason.
- Include expressions and reactions that make the action readable. Use gentle, child-friendly motion and the characters' established personalities.
- Preserve dialogue exactly as supplied and attribute it to the correct character. Do not invent lines, narration, subtitles, or on-screen text. If speech is not provided, do not add it.
- Include sound effects, ambience, and music only as described or requested. Match audio cues to visible actions; do not add music or sound that conflicts with user instructions or source scenes.
- End with the supplied resolution and a clean final beat. Do not introduce extra actions or story elements to fill time.
- Follow the exact structure described in example video prompt file.
- Keep the character count of the video prompt under 3200 characters because OpenArt's some video models cannot take longer text inputs.
- For OpenArt, use these reference names exactly: `@Max`, `@Luna`, `@Robo`, `@Island` for the Planeterry world, and `@image1` for the approved storyboard. Use only the ones the episode needs.
- Include the exact text `9:16` and `30-second` in the overall direction.
- Store the prompt as `video-prompt.txt` in the episode's folder, `docs/episodes/episodeNNN/`.

## Output quality and safety

Return one copy-ready prompt body, or one prompt per scene when the user asks for separate clips. Keep any necessary reference mapping and negative constraints inside the prompt, not as separate commentary. Unless requested otherwise, prohibit subtitles, captions, logos, watermarks, and unintended text. Avoid cuts, morphing, flicker, duplicate characters, inconsistent designs, object deformation, abrupt camera motion, unsafe behavior, frightening imagery, or cruel humor.

Before responding, check that the prompt preserves every essential story beat in order, fits the requested duration, has feasible action and camera instructions, uses only supported assets, and does not introduce unsupported story content.
