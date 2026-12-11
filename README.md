# Awesome Seed Audio 1.5 Prompts

[Open the audio scene generator](https://freebeat.ai/music-generator/seed-audio-1.5?utm_source=github&utm_medium=awesome_repo&utm_campaign=seed_audio_1_5)

Three original scene prompts with playable renders. Set the voice first, give the exact lines, then place music, ambience and effects around them. These previews were generated in Freebeat using **Seed Audio 1.5 Speech**. [Open Seed Audio 1.5 on Freebeat](https://freebeat.ai/music-generator?model=257&utm_source=github&utm_medium=awesome_repo&utm_campaign=seed_audio_1_5) to try the same model.

[简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [Install the skill](SKILL.md)

| In this repo | In Freebeat |
| --- | --- |
| Browse the prompt, play the preview and adapt the dialogue | Open the matched example, paste your prompt in Voice and generate in the studio |

## Text to audio

### Last Train

> Rain on a train platform. A close, steady voice says, "Last train. You coming?" A bell rings once and a low cello note fades.

[Play MP3](previews/train-platform.mp3) · [Open prompt text](data/prompts/train-platform.txt) · [Try it on Freebeat](https://freebeat.ai/music-generator/seed-audio-1.5?utm_source=github&utm_medium=awesome_repo&utm_campaign=seed_audio_1_5#train-platform)

### Late-Night Radio

> Late-night radio. A warm host says, "Good evening. This one is for everyone still awake." Keep soft jazz and radio hiss underneath.

[Play MP3](previews/late-night-radio.mp3) · [Open prompt text](data/prompts/late-night-radio.txt) · [Try it on Freebeat](https://freebeat.ai/music-generator/seed-audio-1.5?utm_source=github&utm_medium=awesome_repo&utm_campaign=seed_audio_1_5#late-night-radio)

### Coffee Spot

> Cup clinks. A bright voice says, "Your morning starts here." Two soft piano notes.

[Play MP3](previews/coffee-spot.mp3) · [Open prompt text](data/prompts/coffee-spot.txt) · [Try it on Freebeat](https://freebeat.ai/music-generator/seed-audio-1.5?utm_source=github&utm_medium=awesome_repo&utm_campaign=seed_audio_1_5#coffee-spot)


## Adapt a recipe

1. Preserve the ordering that makes the voice intelligible. Place ambience under the dialogue and give any foreground effect its own space.
2. Replace the quoted lines with the exact words the character should say. Describe tone, pace and distance.
3. To work with a video reference in BytePlus, specify what the finished audio should sound like. The API reads the video frames from the supplied asset.

See [ByteDance Seed Audio 1.5](https://seed.bytedance.com/en/seedaudio1_5) and the [BytePlus input guide](https://ai.byteplus.com/ark/region:ap-southeast-1/docs/seed-audio-1-5) for supported generation modes and limits. The official text-to-audio API requires dialogue and can place music within that scene.

Want to contribute? Open a pull request with the prompt, its preview, and the model that actually made it.
