# Magnifica Humanitas — an interactive exploration

An immersive, single-page 3D exploration of **Pope Leo XIV's encyclical
*Magnifica Humanitas*** (May 2026) — *"On Safeguarding the Human Person in the
Time of Artificial Intelligence."*

🔗 **Live:** https://mirkodandrea.github.io/magnifica-humanitas/

The eleven core arguments of the encyclical float as living, shader-rendered
nodes along a vertical moral axis — **Babel** (self-exaltation, cool, above)
descending to **Jerusalem** (communion, warm, below). Each node pairs an
*organic* core with a *geometric* wireframe "cage", and the relationship between
the two is itself a meta-narration of the argument: the cage **clamps** onto the
machine (AI), **crushes** in war, **protects** dignity, **weaves** through
society, or **opens and dissolves** into the civilization of love. The more
spiritual a section, the more the organic core dominates; the more systemic, the
more the geometric cage takes over.

## Features

- **Custom GLSL shaders** — domain-warped fbm, per-pixel derivative bump mapping,
  moral-axis world-space lighting, and per-node thematic surfaces.
- **Index dock** — every argument grouped by category; click to fly to it, with
  current/visited tracking. 3D node-clicking works too.
- **Guided tours** — three narrated journeys (Babel & Jerusalem, the AI Thread,
  the Lineage of Social Doctrine) with cinematic camera moves.
- **Per-section narration** — a *Listen* button on each panel plays pre-rendered
  audio (see [NARRATION_TODO.md](NARRATION_TODO.md) for status).
- **Bilingual** — English / Italian, switchable in the top bar (`?lang=it`).
- **Comet-trail edges** — particles descend each connection from Babel to
  Jerusalem, cool→warm, expressing every theme being re-ordered toward communion.

## Running locally

It's a static site (it `fetch`es the source text and audio, so it must be served
over HTTP, not opened as a `file://`):

```sh
python3 -m http.server 8000
# then open http://localhost:8000/
```

## Project layout

| Path | Purpose |
|------|---------|
| `index.html` | The entire app — markup, styles, and Three.js module, self-contained |
| `audio/`, `audio/it/` | Pre-rendered narration MP3s (tours + sections), EN and IT |
| `Magnifica_Humanitas.md` | Full encyclical source text (loaded by the in-app reader) |
| `gen_narration.py` | Idempotent ElevenLabs narration generator (key via env only) |
| `NARRATION_TODO.md` | Narration coverage + how to fill the remaining clips |

## Tech

[Three.js](https://threejs.org/) r0.165 (WebGL2) via CDN import map — no build
step. Narration voiced with [ElevenLabs](https://elevenlabs.io/)
(voice *George*, `eleven_multilingual_v2`), pre-rendered offline.

## License & attribution

The encyclical text is the work of its author. This repository is an independent,
non-commercial interactive presentation built for study and contemplation.
