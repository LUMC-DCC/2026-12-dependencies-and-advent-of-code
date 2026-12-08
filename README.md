# Coding Café — 8 December 2026

**Pin your dependencies, so your code still runs next year. Then: Advent of Code.**
Tuesday 8 Dec, 13:00–14:30, T-00-012. Drop in, no registration.

The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).

## What's here

| Folder | Contents |
| --- | --- |
| `slides/` | The slide deck (Slidev). Entry: `slides/slides.md` |
| `demo/analysis_final_v4/` | The demo script: written for pandas 1.x, broken on today's pandas. |
| `demo/solutions/` | The same script fixed five ways: pip + `requirements.txt`, uv, conda (Miniforge), updating the code, and Poetry |
| `demo/r/` | The R version with renv (`renv.lock`) |
| `demo/RUNSHEET.md` | Running order, live commands, the AI prompt |
| `advent/` | Advent of Code starter code in Python and R, and how we play |

## Running order (90 min)

| Min | Section |
| --- | --- |
| 0–5 | Welcome, poll |
| 5–15 | Hook: `analysis_final_v4` breaks; what is a dependency |
| 15–22 | Time capsule exercise |
| 22–40 | Pin it: pip, uv, Poetry, conda, renv; or update the code; the same in PyCharm |
| 40–45 | An AI writes `requirements.txt`, we check it |
| 45–50 | What a dependency file doesn't capture; break |
| 50–85 | Advent of Code in pairs |
| 85–90 | Poll, close |

## Credits

The talk is built on the CodeRefinery lesson
[Reproducible research](https://coderefinery.github.io/reproducible-research/)
([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), doi:10.5281/zenodo.16410659), with material from
Aalto Scientific Computing's [Python for Scientific Computing](https://aaltoscicomp.github.io/python-for-scicomp/)
and the Carpentries Incubator lesson [Building Better Research Software](https://carpentries-incubator.github.io/better-research-software/)
(both CC BY 4.0). Adapted slides are marked. None of these projects endorse this deck.

[Advent of Code](https://adventofcode.com/) is made by Eric Wastl; it is a registered trademark and the puzzles
are © Advent of Code. This repository contains only our own starter code, no puzzle text or inputs.

The visual style is inspired by [Casual yet professional](https://www.figma.com/community/file/1387156853970267522)
by Noah Levin (Figma Community, CC BY 4.0).

## Licence

- Slides and text: [CC BY 4.0](LICENSE)
- Code (`demo/`, `advent/`, `slides/layouts/`, `slides/style.css`, `.github/`): [Apache-2.0](LICENSE-CODE)

## How to cite

See [CITATION.cff](CITATION.cff), or use "Cite this repository" on GitHub.

## Funding

This publication is part of the project ‘LUMC-DCC: Expanding capacity for Research Software Training and
Community building to improve the interoperability of research data’ with file number 500.030.2403 of the
research programme ‘Versterken lokale en thematische DCC’s’ which is (partly) financed by the Dutch Research
Council (NWO) under the grant https://doi.org/10.61686/KEASL30181.

## Run it

```bash
npm install
npm run dev
```

Pushing to `main` deploys the deck to GitHub Pages via `.github/workflows/deploy.yml`.
