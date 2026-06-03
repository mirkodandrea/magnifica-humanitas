# Narration — incomplete clips

Per-section narration MP3s live in `audio/` (English) and `audio/it/` (Italian),
named `narr-<node-id>.mp3`. They play from the **Listen** button in each section
panel. Sections without a clip show the Listen button **disabled** ("N/A" / "N/D").

## Status

| Section (node id)   | English | Italian |
|---------------------|:-------:|:-------:|
| construction        |   ✅    |   ✅    |
| living-tradition    |   ✅    |   ✅    |
| human-dignity       |   ✅    |   ✅    |
| principles          |   ✅    |   ✅    |
| ai-tool             |   ✅    |   ✅    |
| transhumanism       |   ✅    | ❌ TODO |
| truth               |   ✅    | ❌ TODO |
| work                |   ✅    | ❌ TODO |
| freedom             |   ✅    | ❌ TODO |
| culture-power       |   ✅    |   ✅    |
| civilization-love   |   ✅    |   ✅    |

**Missing: 4 Italian clips** — `transhumanism`, `truth`, `work`, `freedom`.
They were not generated because the ElevenLabs account hit its credit quota
(~500 credits needed per clip). English is complete (11/11); Italian is 7/11.

## How to finish them

When ElevenLabs credits are available (need ~2,200 for the 4 missing clips):

```sh
ELEVEN_KEY='sk_...' python3 gen_narration.py
```

`gen_narration.py` is **idempotent**: it skips every `narr-*.mp3` that already
exists and generates only the missing ones, so it's safe to re-run. It stops
early and tells you if the quota is hit again.

Voice: "George" (`JBFqnCBsd6RMkjVDRZzb`), model `eleven_multilingual_v2`.
The exact narration scripts for all 22 clips are embedded in the script.

## Security

The API key is read only from the `ELEVEN_KEY` environment variable and is never
written to disk. Do not paste a key into `gen_narration.py` or any committed file.
