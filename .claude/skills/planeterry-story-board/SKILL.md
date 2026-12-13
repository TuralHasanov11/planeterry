---
name: planeterry-story-board
description: Create image-generation prompts for sequential, image-only Planeterry storyboard grids.
---

# Planeterry Storyboard Image Prompt

Turn the supplied scenes—normally created with the [Planeterry story-generation skill](../planeterry-story-generation/SKILL.md)—into a ready-to-paste prompt for an image-generation platform such as OpenArt. The deliverable is a prompt for **one storyboard sheet made of images only**, not a written storyboard, script, or set of separate images.

## Source material and reference priority

Use the supplied scenes as the source of truth for story events, scene order, actions, props, and locations. Refer to the [character bibles](../../../docs/characters) for each character's identity and visual traits and the [world-building references](../../../docs/world-building) for Planeterry's settings.

Use the bundled [storyboard_image.png](storyboard_image.png) as the default visual reference. In OpenArt prompts, reference it with the exact token `@image1`, the name OpenArt gives an uploaded image; do not add a reminder to attach it. If the user supplies a different reference image, use that reference as requested. A reference image guides visual style and panel presentation, not the source of truth for the new story. Do not copy its actions, props, setting, or plot unless they also appear in the supplied scenes. Preserve scene content if it conflicts with the reference, and do not invent story beats or add unsupported characters, props, or locations.

## Choose and map the panels

Create exactly **6, 9, or 12 panels**, using the count requested by the user. If no count is specified, use 6 for a typical 30-second story. Choose 9 or 12 when the user requests more visual beats or the scenes contain enough distinct actions to benefit from them.

- Arrange 6 panels in a **3-column × 2-row** grid, 9 in a **3 × 3** grid, or 12 in a **4 × 3** grid.
- Numbering is only for the prompt's instructions. The generated image must have no numbers, labels, letters, or other text.
- Read panels left to right, then top to bottom. Show the story in the exact chronological order of the supplied scenes.
- Give each panel one clear, readable visual moment. Keep the main action and characters large enough to recognize at a glance.
- If there are more panels than supplied scenes, divide only actions or beats already described into consecutive moments; do not invent events. If there are fewer panels, combine adjacent beats only when their order and meaning remain clear. Never omit a key event to force a layout.
- If the requested panel count cannot represent the supplied scenes clearly, ask the user whether to change the panel count or provide a shorter scene selection.

## Build the image-generation prompt

Write one platform-agnostic prompt with:

1. **Canvas and grid:** Request one complete storyboard contact sheet with the exact panel count and grid above, equal-sized panels, consistent spacing or clean gutters, and clear separation between panels. Do not ask for a collage of unrelated images or multiple output files.
2. **Reference-image guidance:** For OpenArt, include `@image1` (or the user's chosen reference token) and direct the model to use it for visual style and panel presentation, not to reproduce its story.
3. **Continuity guidance:** Refer to characters by name and rely on their existing OpenArt character references for appearance. Do not repeat character descriptions, since their images and descriptions are already configured there. Keep props, environment, lighting, and screen direction consistent across panels.
4. **Panel-by-panel content:** Describe each panel as a concise visual instruction: the scene beat, who is present, their action and expression, important props, and relevant background. Preserve cause and effect and make each panel read as the next moment in the same short film.
5. **Image-only restrictions:** Explicitly prohibit all visible text anywhere in the image—captions, titles, dialogue, subtitles, speech bubbles, sound-effect words, panel numbers, signs, logos, watermarks, and UI. The panels must communicate only through visuals. Do not render narration or dialogue from the source scenes.
6. **Rendering constraints:** Ask for polished, child-friendly animation imagery in the reference's style, clear silhouettes, expressive faces, uncluttered compositions, coherent lighting, and no panel bleed, duplicate panels, extra panels, missing panels, or merged scenes.

Include all important exclusions—especially text, extra or missing panels, duplicated or out-of-order scenes, unwanted characters or props, clutter, and panel overlap—in the main prompt. Do not produce a separate negative-prompt field unless the user asks for one.

## Output

Use [example-storyboard-prompt.md](example-storyboard-prompt.md) as a model for prompt detail, panel mapping, and reference-image guidance. Do not reuse its episode-specific content for other stories.

Return only the complete, copy-ready prompt body as plain text. Do not add a heading, label, code fence, separate negative-prompt field, or explanatory note.

Do not generate or save an image, write narration or dialogue, add timing or camera-edit notes, or produce a separate prose storyboard. Do not ask which image platform will be used unless the user requests platform-specific syntax.

Store the prompt in a single text file named `storyboard-prompt.txt` in the episode's folder, `docs/episodes/episodeNNN/`.

## Refinement prompts

When the user has generated a storyboard and wants something fixed, write a refinement prompt instead of a new storyboard prompt. The user attaches the storyboard they chose as `@image1`.

- Name the panel by position, such as "the top-left panel", and say exactly what should change.
- When a character looks wrong, refer to their saved reference (`@Max`, `@Luna`, or `@Robo`) and say the panel must match it.
- Say that every other panel, the grid, the style, and the story order stay exactly as they are in `@image1`.
- Keep it to a few sentences and cover only what the user asked for.

Show the refinement prompt in the chat in a code block, and say which references to attach. Do not overwrite `storyboard-prompt.txt`.