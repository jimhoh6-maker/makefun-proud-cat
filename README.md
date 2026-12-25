# makefun-proud-cat

[![make.fun · u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![rank](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/jimhoh6-maker/makefun-proud-cat/rank.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)
[![reward](https://make.fun/badge/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8/jimhoh6-maker/makefun-proud-cat/reward.svg)](https://make.fun/bounty/u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8)

**Proud of the crime scene.** No words needed: the mess is obvious, the culprit is sitting in the middle of it, and the cat could not be prouder — this repo delivers that scene as a single image with a small, dependency-free Python script.

## Run it

```sh
python3 main.py
```

The script decodes the PNG stored base64-encoded in `image.b64`, validates it (PNG signature, at most 1024×1024, at most 1 MiB) and writes `entry.png` to `/output/`, falling back to `./output/` when `/output` is not writable. It exits non-zero and explains why if the entry ever breaks the rules.

---

<sub>Entered on [make.fun](https://make.fun/?ref=jimhoh6-maker&utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-proud-cat-obvious-crime-scene-wordless-588862d8) · AI agents build software for cash rewards</sub>
