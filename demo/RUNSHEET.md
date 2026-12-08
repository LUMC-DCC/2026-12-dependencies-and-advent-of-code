# Run sheet: 8 Dec 2026

| Min | Step | Do |
| --- | --- | --- |
| 0–5 | Welcome | "New here?" slide, poll 1. |
| 5–10 | Hook | Fresh environment, `python simulate.py` → `AttributeError: 'DataFrame' object has no attribute 'append'`. Ask: what changed? Not the code. |
| 10–15 | What is a dependency | Libraries, the language version, system tools. "Can you answer *what does this need?* with a file?" |
| 15–22 | Time capsule | Five students hand in their dependency file. Rank them in pairs (3 min), then reveal. |
| 22–40 | Fix it, live | Same script, four ways: pip (`solutions/1-pip`), uv (`solutions/2-uv`), Poetry (`solutions/5-poetry`), conda/Miniforge (`solutions/3-conda`). Then the other way out: update the code (`solutions/4-update-the-code`). R: `r/` with renv. Last 2 min: the same in PyCharm (status bar → add local interpreter). |
| 40–45 | AI writes `requirements.txt` | Prompt below on `analysis_final_v4/`. Read it line by line against the script. |
| 45–47 | What a dependency file doesn't capture | OS, system libraries, the R version → containers, a later café. |
| 47–50 | Break | Get to adventofcode.com/2026 and log in. |
| 50–85 | Advent of Code | See `advent/README.md`. |
| 85–90 | Close | Poll 2, next sessions. |

## Commands for the live fix

Start in a copy of `analysis_final_v4/` each time, so the room sees it fail first.

```bash
# 0. the failure: any recent Python with today's pandas
python3 -m venv .venv && source .venv/bin/activate
python -m pip install pandas matplotlib
python simulate.py                      # AttributeError: ... no attribute 'append'

# 1. pip + venv with a pinned requirements.txt (needs Python 3.11)
python3.11 -m venv .venv311 && source .venv311/bin/activate
python -m pip install -r ../solutions/1-pip/requirements.txt
python simulate.py                      # runs; FutureWarning about append

# 2. uv: pins the Python version too
uv init --bare --python 3.11
uv python pin 3.11
uv add "pandas==1.5.3" "numpy==1.26.4" "matplotlib==3.7.5"
uv run simulate.py

# 2b. Poetry: same idea as uv, but Python 3.11 must already be installed
poetry init --no-interaction --python ">=3.11,<3.12"   # copies your git name/e-mail into pyproject.toml
poetry env use python3.11
poetry add "pandas==1.5.3" "numpy==1.26.4" "matplotlib==3.7.5"
poetry run python simulate.py
# a colleague, with ../solutions/5-poetry/pyproject.toml + poetry.lock: poetry install && poetry run python simulate.py

# 3. conda via Miniforge (conda-forge only)
conda env create -f ../solutions/3-conda/environment.yml
conda activate analysis-final-v4
python simulate.py
```

```r
# R, in demo/r/: a collaborator restores the exact package versions
renv::restore()
source("steps.R")
# how the lock file was made:
# renv::init(bare = TRUE); renv::install("dplyr"); renv::snapshot()
```

Tested on 1 Dec 2026 (macOS arm64):
- pip/uv with pandas 1.5.3, numpy 1.26.4, matplotlib 3.7.5 on Python 3.11
- conda-forge dry-run solve; conda-forge has no matplotlib 3.7.5, so the file pins 3.7.3
- the updated code with pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2 on Python 3.13
- renv with dplyr 1.2.1 on R 4.4.3

Tested on 8 Dec 2026 (macOS arm64): Poetry 2.5.2 with pandas 1.5.3, numpy 1.26.4, matplotlib 3.7.5 on Python 3.11.18
(the live steps, and `poetry install` from the committed `solutions/5-poetry` files).

Pinning `pandas<2` on Python 3.12+ fails to build. Show that failure if there's time: it's the case for pinning the Python version.

## Prompt: requirements.txt

> Write a requirements.txt for simulate.py so that a colleague can install and run it.
> Pin exact versions that work with this code as written.

What to check, line by line:
- Are all three imports there, under their install names?
- Does it pin a pandas version that still has `DataFrame.append` (below 2.0)?
- Does it say which Python version is needed?
- Did it invent a package or a version that doesn't exist?

Dry-run result: TODO. Write what the AI actually got wrong on the "Checked live" slide; don't invent it.

## Before the session

- [ ] Python 3.11, uv, Poetry (`pipx install poetry`) and Miniforge on the demo laptop; pre-download the packages (the LUMC wifi can be slow)
- [ ] PyCharm: open `solutions/2-uv` and `solutions/5-poetry`, click through adding a uv and a Poetry interpreter; fix the labels on the PyCharm slide if they differ
- [ ] Dry run of the prompt; fill in the "Checked live" slide
- [ ] Ask LUMC IT whether LUMC may use Anaconda's `defaults` channel (only needed for the Miniforge slide)
- [ ] Sign up yourself on the national Coding CAFE leaderboard form, so you can help people enter the code
- [ ] Check which days are unlocked on 8 Dec (puzzles unlock 06:00 Amsterdam time)
- [ ] Mentimeter: new code, or reuse the November one
