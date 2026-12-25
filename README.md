# explain-in-60

Source files for the YouTube Shorts channel **Explain in 60** (@explain.in60s): 60-second, 9:16 English motion-graphic explainers.

## Layout

- `epNN/`: one folder per episode.
  - `vo.py`: narration script (Kokoro TTS, voice `am_michael`)
  - `audio.py`: music + SFX synthesis (numpy) and the voice mix
  - `body.py` / `scene.py`: Picsart scene builder, which writes `scene.json`
  - `scene.json`: the scene rendered in Picsart Media Studio
- `tools/early/`: early pipeline scripts and prompts.
- `*.md`: strategy and research notes.

## Not in git

Rendered media (`*.mp4`, `*.wav`, `*.m4a`), TTS models and virtualenvs are ignored. Finished videos are kept in Picsart Drive. Audio can be rebuilt with:

    python epNN/vo.py && python epNN/audio.py
    ffmpeg -i epNN/audio.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k epNN/audio.m4a

Run these from a folder that holds `models/kokoro-v1.0.onnx` and `models/voices-v1.0.bin`, from the [kokoro-onnx releases](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0).
