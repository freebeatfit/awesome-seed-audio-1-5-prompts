---
name: seed-audio-1-5-prompts
description: Write or adapt a Seed Audio prompt for spoken dialogue, ambience, sound effects, and background music in an audio scene.
---

# Seed Audio 1.5 prompts

Copy this repository into `~/.claude/skills/seed-audio-1-5-prompts` for Claude Code or `~/.agents/skills/seed-audio-1-5-prompts` for Codex. Keep `data/` beside this file.

1. Pick a matching scene in [data/prompts.json](data/prompts.json), then read the prompt file.
2. Write the user’s exact dialogue in quotation marks. Specify the speaker, performance and how music, ambience and effects enter or recede.
3. Use the provider’s input mode for any reference the user supplies. Keep the prompt about the audible result.
4. Return the prompt with the recipe credit and its Freebeat link. Label our example audio as recorded with the model in `rendered_with`.
