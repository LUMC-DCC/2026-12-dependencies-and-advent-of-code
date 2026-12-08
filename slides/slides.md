---
theme: default
title: Coding Café — Pin your dependencies (and Advent of Code)
info: |
  ## Coding Café — December 2026
  Recording and pinning the dependencies of research code in Python and R, then Advent of Code together.
  Built on the CodeRefinery lesson "Reproducible research" (CC BY 4.0).
layout: cover
transition: slide-left
duration: 90min
mdc: true
colorSchema: light
fonts:
  sans: 'IBM Plex Sans'
  serif: 'DM Serif Display'
  mono: 'IBM Plex Mono'
---

# Pin your dependencies

…so your code still runs next year. Then: Advent of Code.

<div class="meta">
<strong>Coding Café</strong> · Tuesday 8 December 2026 · 13:00–14:30 · T-00-012<br/>
LUMC Research Software Training · built on CodeRefinery’s lesson “Reproducible research” (CC BY 4.0)
</div>

::bottom::

The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).

<!--
Running order (90 min): welcome 0–5 · hook 5–10 · what is a dependency 10–15 · time capsule 15–22 ·
pin it 22–40 · AI writes requirements.txt 40–45 · what it doesn't capture 45–47 · break 47–50 ·
Advent of Code 50–85 · close 85–90.
Demo steps: demo/RUNSHEET.md. TODO: confirm the time (13:00–14:30 assumed, as in November); room from ClickUp.
-->

---
layout: default
---

# New here? This is the Coding Café

<div class="grid grid-cols-[4fr_5fr] gap-10 mt-4 items-start">

<div>

<div class="text-lg leading-relaxed">

The monthly meetup for everyone at LUMC who writes code for research: a short talk, then time to discuss questions and solve problems together.

</div>

<p class="mt-4" style="color: var(--cc-muted)">By and for the LUMC research community. Suggest a topic, or lead a session yourself.</p>

<div class="flex items-center gap-5 mt-6">
<img src="/img/cafe/newsletter-qr.svg" alt="QR code: sign up for the newsletter" style="width: 9.5rem; height: 9.5rem" />
<div>
<h3 style="font-family: 'DM Serif Display', Georgia, serif; font-weight: 400; font-size: 1.4rem; color: var(--cc-blue); margin: 0 0 0.3rem">Join the newsletter</h3>
<p class="text-sm m-0" style="color: var(--cc-muted)">Scan to hear about the next sessions and trainings.</p>
</div>
</div>

</div>

<div>
<img src="/img/cafe/website-cafe.png" alt="The Coding Café page on the LUMC Research Software Training website" style="border-radius: 8px; box-shadow: 0 1px 4px rgba(22,32,46,0.15)" />
<p class="text-sm mt-3" style="color: var(--cc-muted)"><a href="https://lumc-dcc.github.io/research_software_training/cafe">lumc-dcc.github.io/research_software_training</a> · sessions, slides, training calendar</p>
</div>

</div>

<!--
~1 min, for newcomers. Ask: who is here for the first time? Welcome them.
-->

---
layout: statement
color: sky
---

# Quick poll: who's here?

<div class="flex items-center gap-14 mt-2">
<div>
<div style="font-size: 2rem; line-height: 1.2; color: var(--cc-muted)">menti.com</div>
<div style="font-size: 3.6rem; line-height: 1.1; font-weight: 600; color: var(--cc-ink); letter-spacing: 0.02em">7718 8187</div>
<p class="mt-4">Anonymous, a few quick questions.</p>
</div>
<img src="/img/menti-qr.png" alt="QR code for the Mentimeter poll, code 7718 8187" style="width: 14rem; height: 14rem; border-radius: 8px" />
</div>

<!--
~3 min. TODO: this is the November Mentimeter code and QR. Make a December presentation or reuse this one,
and update both. Questions: first Coding Café? language? how do you install packages today (just install / venv / conda / renv / don't know)?
-->

---
layout: agenda
---

# Today

::right::

1. Why code breaks when nobody changed it <em>5–15</em>
2. Time capsule <em>15–22</em>
3. Pin it: pip, uv, Poetry, conda, renv, PyCharm <em>22–40</em>
4. An AI writes the requirements <em>40–45</em>
5. Advent of Code <em>50–85</em>

<!--
~30 s. First half is a short talk with one exercise and one live fix. Second half we play.
-->

---
layout: default
---

# `analysis_final_v4`

<div class="mt-4 text-xl max-w-3xl">

It ran fine in 2022. Nobody touched it. Today, on a new laptop:

</div>

```text
$ python simulate.py
Traceback (most recent call last):
  File "simulate.py", line 21, in <module>
    rows = rows.append(
AttributeError: 'DataFrame' object has no attribute 'append'
```

<div v-click class="mt-6 text-lg max-w-3xl" style="color: var(--cc-muted)">

The code didn't change. pandas did: `DataFrame.append` was removed in pandas 2.0.

</div>

<!--
Hook, 5 min. Run it live: fresh venv, pip install pandas matplotlib, python simulate.py.
Ask: what changed? Who has had this? Then click.
-->

---
layout: section
color: blue
number: "01"
---

# What is a dependency?

Everything your code needs that isn't your code.

---
layout: default
---

# Your code needs more than your code

<div class="cc-points" style="--n:3">

<div class="cc-point">
<span class="n">①</span>
<h3>Packages</h3>
<p class="lead">pandas, matplotlib, dplyr…</p>
<p class="mt-2">and the packages they need in turn</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>The language</h3>
<p class="lead">Python 3.11 or 3.13? R 4.4 or 4.5?</p>
<p class="mt-2">pandas 1.5 doesn't install on new Python</p>
</div>

<div class="cc-point">
<span class="n">③</span>
<h3>The system</h3>
<p class="lead">Operating system, compilers, libraries</p>
<p class="mt-2">A dependency file can't hold these. More on that at the end.</p>
</div>

</div>

<Credit src="coderefinery" />

<!--
~3 min. CodeRefinery's framing: the recipe (your code) needs ingredients (data) and pots and pans (libraries).
Today is about ① and ②.
-->

---
layout: statement
color: mint
---

# Can you answer “what does this need?” with a file?

<p>If the answer is in your head, or in a README sentence, it will be wrong in a year.</p>

<Credit src="coderefinery" />

<!--
~1 min. Paraphrased from CodeRefinery's "Reproducible dependencies and environments".
-->

---
layout: default
---

# One file, per language

| | Install from | The file you commit |
|---|---|---|
| **Python** · pip + venv | PyPI | `requirements.txt` |
| **Python** · uv | PyPI | `pyproject.toml` + `uv.lock` |
| **Python** · Poetry | PyPI | `pyproject.toml` + `poetry.lock` |
| **Python, R, tools** · conda | conda-forge | `environment.yml` |
| **R** · renv | CRAN, Bioconductor | `renv.lock` |

<div class="cc-foot">
The file both documents the dependencies and installs them. Pick one tool per project.
</div>

<Credit src="coderefinery" />

<!--
~2 min. CodeRefinery: "Install them from a file which documents them at the same time."
Don't compare tools in depth here; the live fix shows each.
-->

---
layout: section
color: green
number: "02"
---

# Time capsule

Five students hand in the same project. Whose still runs in five years?

---
layout: default
class: green
---

# Rank them: whose will still run?

<div class="grid grid-cols-5 gap-2 mt-4 cc-code-sm">

<div>
<div class="cc-label">A</div>

```python
# simulate.py
import pandas
import matplotlib
```

</div>

<div>
<div class="cc-label">B</div>

```text
README:
"Install pandas,
numpy and
matplotlib."
```

</div>

<div>
<div class="cc-label">C</div>

```text
pandas
numpy
matplotlib
stathelp @
  git+https://…
  @main
```

</div>

<div>
<div class="cc-label">D</div>

```text
pandas==1.5.3
numpy==1.26.4
matplotlib==3.7.5
stathelp @
  git+https://…
  @3f9c2e1
```

</div>

<div>
<div class="cc-label">E</div>

```text
# Python 3.11
pandas==1.5.3
numpy==1.26.4
matplotlib==3.7.5
stathelp==0.4.2
```

</div>

</div>

<div class="cc-foot">
Discuss with your neighbour for 3 minutes, then we vote.
</div>

<Credit src="coderefinery" />

<!--
~7 min including the reveal. After CodeRefinery exercise Dependencies-1 / Reproducibility-1 ("Time-capsule of dependencies"),
rewritten for our demo script. stathelp is made up.
-->

---
layout: default
class: green
---

# The answer: E, then D

<div class="cc-points" style="--n:3">

<div class="cc-point">
<span class="n">①</span>
<h3>A, B, C</h3>
<p class="lead">Install whatever is newest on the day.</p>
<p class="mt-2">That's how <code>simulate.py</code> broke. C also follows a moving branch.</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>D</h3>
<p class="lead">Pinned, but a commit hash on GitHub.</p>
<p class="mt-2">Works, until the repository moves or disappears.</p>
</div>

<div class="cc-point">
<span class="n">③</span>
<h3>E</h3>
<p class="lead">Every version pinned, and the Python version written down.</p>
<p class="mt-2">Released versions stay on PyPI.</p>
</div>

</div>

<Credit src="coderefinery" />

<!--
CodeRefinery's answer: D and E are both good, E slightly better because version numbers are easier to read than hashes.
We add: write down the Python version too.
-->

---
layout: section
color: teal
number: "03"
---

# Pin it

The same script, fixed five ways.

---
layout: default
class: teal
---

# How tight to pin?

<div class="cc-cols mt-4">

<div>

```text
pandas            # anything: breaks one day
pandas>=1.5       # a floor: still breaks
pandas>=1.5,<2    # a range: for packages others install
pandas==1.5.3     # exact: for an analysis or a paper
```

</div>

<div class="cc-panel">
<h3>Rule of thumb</h3>
<p>Writing an analysis? Pin exact versions, including the language.</p>
<p>Writing a package others install? Give ranges, and let their lock file pin.</p>
</div>

</div>

<Credit src="aalto" />

<!--
~2 min. The Aalto/CodeRefinery Python lesson makes the same split: pin for reproducing results, ranges for package authors.
-->

---
layout: default
class: teal
---

# pip + venv: `requirements.txt`

```bash
python3.11 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python simulate.py
```

```text
# Needs Python 3.11: pandas 1.5.3 has no wheels for newer Python.
matplotlib==3.7.5
numpy==1.26.4
pandas==1.5.3
```

<div class="cc-foot">
Comes with Python. It can't pin Python itself: write the version in a comment and in the README.
</div>

<Credit src="better" />

<!--
~3 min, live. demo/solutions/1-pip. Make the file with pip freeze > requirements.txt in a clean venv,
then trim it to what you import (Better Research Software ep. 3).
-->

---
layout: default
class: teal
---

# uv: pins Python too

```bash
uv init --bare --python 3.11
uv python pin 3.11                  # writes .python-version
uv add "pandas==1.5.3" "numpy==1.26.4" "matplotlib==3.7.5"
uv run simulate.py                  # creates .venv, installs, runs
```

<div class="cc-points mt-6" style="--n:3">
<div class="cc-point"><span class="n">①</span><p class="lead"><code>pyproject.toml</code>: what you asked for</p></div>
<div class="cc-point"><span class="n">②</span><p class="lead"><code>uv.lock</code>: everything that got installed</p></div>
<div class="cc-point"><span class="n">③</span><p class="lead"><code>.python-version</code>: which Python</p></div>
</div>

<Credit src="aalto" />

<!--
~3 min, live. demo/solutions/2-uv. Commit all three, never .venv. A colleague runs: uv run simulate.py.
uv downloads Python 3.11 itself if it's missing. No admin rights needed.
-->

---
layout: default
class: teal
---

# Poetry: same idea, older tool

```bash
poetry init --no-interaction --python ">=3.11,<3.12"
poetry env use python3.11           # Poetry won't download Python for you
poetry add "pandas==1.5.3" "numpy==1.26.4" "matplotlib==3.7.5"
poetry run python simulate.py
```

<div class="cc-points mt-6" style="--n:3">
<div class="cc-point"><span class="n">①</span><p class="lead"><code>pyproject.toml</code>: what you asked for</p></div>
<div class="cc-point"><span class="n">②</span><p class="lead"><code>poetry.lock</code>: everything that got installed</p></div>
<div class="cc-point"><span class="n">③</span><p class="lead"><code>requires-python</code>: which Python, but you install it</p></div>
</div>

<!--
~3 min, live. demo/solutions/5-poetry. A colleague runs: poetry install, then poetry run python simulate.py.
Difference with uv: Poetry needs Python 3.11 already installed. Already on Poetry? Keep it; no need to switch.
poetry init copies your git name and e-mail into pyproject.toml: it's on screen.
For a script (not a package), the committed file sets package-mode = false, so poetry install only installs the dependencies.
-->

---
layout: default
class: teal
---

# conda, via Miniforge: `environment.yml`

<div class="cc-cols">

<div>

```yaml
name: analysis-final-v4
channels:
  - conda-forge
  - nodefaults
dependencies:
  - python=3.11
  - matplotlib=3.7.3
  - numpy=1.26.4
  - pandas=1.5.3
```

</div>

<div>

```bash
conda env create -f environment.yml
conda activate analysis-final-v4
python simulate.py
```

<div class="cc-panel mt-4">
<h3>Use Miniforge</h3>
<p>Free, and only the community <code>conda-forge</code> channel. Anaconda’s own channel has licence terms for organisations.</p>
</div>

</div>

</div>

<!--
~3 min. demo/solutions/3-conda. Good when you need non-Python tools (R, compilers, bioinformatics tools via bioconda).
Note: conda-forge has no matplotlib 3.7.5, so the file pins 3.7.3. Versions differ between PyPI and conda-forge.
TODO: LUMC IT's position on the Anaconda defaults channel. Until then, don't say whether LUMC is allowed to use it.
-->

---
layout: default
class: teal
---

# R: `renv`

```r
renv::init()          # a project library, just for this project
install.packages("dplyr")
renv::snapshot()      # write renv.lock: every package and version
```

```r
renv::restore()       # a colleague: install exactly what renv.lock says
```

<div class="cc-foot">
Commit <code>renv.lock</code>, <code>.Rprofile</code> and <code>renv/activate.R</code>. renv records the R version but doesn't install it.
</div>

<!--
~2 min. demo/r: steps.R with dplyr 1.2.1 on R 4.4.3. renv's own docs: "renv is not a panacea for reproducibility".
To pin R itself: rig, or a container.
-->

---
layout: default
class: teal
---

# Or: update the code

````md magic-move
```python
rows = pd.DataFrame(columns=["participant", "day", "steps"])
for participant in range(1, 6):
    for day in range(1, 29):
        steps = int(rng.normal(loc=6000 + 400 * participant, scale=1500))
        rows = rows.append(
            {"participant": participant, "day": day, "steps": steps},
            ignore_index=True,
        )
```
```python
records = []
for participant in range(1, 6):
    for day in range(1, 29):
        steps = int(rng.normal(loc=6000 + 400 * participant, scale=1500))
        records.append({"participant": participant, "day": day, "steps": steps})
rows = pd.DataFrame(records)
```
````

<div class="cc-foot">
Runs on today's pandas 3. Then pin today's versions, or it breaks again in a few years.
</div>

<!--
~2 min. demo/solutions/4-update-the-code, tested with pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, Python 3.13.
Pin the old versions to reproduce a published result; update the code to keep using it.
-->

---
layout: default
class: teal
---

# In PyCharm: same files, same tools

<p class="lead">Status bar, bottom right: which Python does this project use? Click it to add a local interpreter.</p>

| You have | Interpreter type | Then |
|---|---|---|
| `requirements.txt` | Virtualenv | Open the file → **Install requirements** |
| `pyproject.toml` + `uv.lock` | uv | In `pyproject.toml` → **uv Sync** |
| `pyproject.toml` + `poetry.lock` | Poetry | PyCharm offers to set it up; after edits → **poetry lock** |
| `environment.yml` | conda | `conda env create -f environment.yml`, then pick the existing env |

<div class="cc-foot">
Runs in the terminal but not in PyCharm? They're using two different Pythons. Check the status bar.
</div>

<!--
~2 min, live if time. Open demo/solutions/2-uv (or 5-poetry) in PyCharm, show the status bar, then Add Local Interpreter.
PyCharm doesn't replace the tools: it runs uv, Poetry, pip or conda for you and reads the same files. What you commit doesn't change.
Labels from the PyCharm 2026.3 help (uv, Poetry, interpreter, requirements.txt pages). The installed version here is 2026.1.5,
and the menu around "Add Local Interpreter" differs between versions: click through it on the demo laptop first.
Interpreter types in 2026.3: Virtualenv, conda, Pipenv, Poetry, uv, Hatch.
-->

---
layout: statement
color: mint
---

# Commit the file that describes the environment. Never the environment.

<p>Yes: requirements.txt, uv.lock, poetry.lock, environment.yml, renv.lock.<br/>No: the .venv/ and renv/library/ folders.</p>

<!--
~1 min. Add the environment folders to .gitignore. uv and renv do this for you.
-->

---
layout: section
color: plum
number: "04"
---

# An AI writes the requirements

It drafts. We check every line.

---
layout: default
class: plum
---

# The AI writes `requirements.txt`, we check it

<div class="cc-panel mt-4">

> Write a requirements.txt for simulate.py so that a colleague can install and run it. Pin exact versions that work with this code as written.

</div>

<div class="cc-points mt-6" style="--n:4">
<div class="cc-point"><span class="n">①</span><p class="lead">All three imports, by install name?</p></div>
<div class="cc-point"><span class="n">②</span><p class="lead">A pandas that still has <code>append</code>?</p></div>
<div class="cc-point"><span class="n">③</span><p class="lead">The Python version?</p></div>
<div class="cc-point"><span class="n">④</span><p class="lead">Any package or version that doesn't exist?</p></div>
</div>

<!--
~4 min, live. Then install from its file in a clean environment: the only real check is running it.
Common failure modes to watch for: today's pandas, no Python version, invented version numbers.
-->

---
layout: default
class: plum
---

# Checked live: TODO

<div class="mt-6 text-lg max-w-3xl">

TODO: what the AI got wrong in the dry run.

</div>

<!--
Fill in from the dry run (demo/RUNSHEET.md). Don't invent it.
-->

---
layout: default
---

# What a dependency file doesn't capture

<div class="cc-points" style="--n:3">
<div class="cc-point"><span class="n">①</span><h3>The operating system</h3><p>Windows, macOS, the cluster’s Linux</p></div>
<div class="cc-point"><span class="n">②</span><h3>System libraries</h3><p>compilers, GDAL, pandoc, LaTeX</p></div>
<div class="cc-point"><span class="n">③</span><h3>Sometimes the language</h3><p>pip and renv don’t install Python or R</p></div>
</div>

<div v-click class="cc-foot text-base" style="color: var(--cc-ink)">

For that: containers, a whole operating system in one file. A future Coding Café.

</div>

<Credit src="better" />

<!--
~2 min. Better Research Software: "Truly reproducible environments are difficult to attain"; containers are the next step.
-->

---
layout: default
---

# To keep going

<div class="mt-3">

| Resource | For |
|---|---|
| **CodeRefinery** · [Recording dependencies](https://coderefinery.github.io/reproducible-research/dependencies/) | the lesson this talk is built on |
| **Aalto / CodeRefinery** · [Dependency management](https://aaltoscicomp.github.io/python-for-scicomp/dependencies/) | uv, pixi, conda, pinning and exporting |
| **Carpentries** · [Better Research Software, ep. 3](https://carpentries-incubator.github.io/better-research-software/03-reproducible-dev-environment.html) | venv + pip step by step |
| [uv](https://docs.astral.sh/uv/) · [Poetry](https://python-poetry.org/docs/) · [Miniforge](https://conda-forge.org/download/) · [renv](https://rstudio.github.io/renv/articles/renv.html) | the tools |
| **The Turing Way** · [Package management](https://book.the-turing-way.org/reproducible-research/renv/renv-package) | why separate environments |

</div>

<!--
CodeRefinery: CC BY 4.0, doi.org/10.5281/zenodo.16410659. This deck adapts their lesson; CodeRefinery does not endorse it.
Visual style inspired by "Casual yet professional" by Noah Levin (Figma Community, CC BY 4.0).
-->

---
layout: statement
color: sky
---

# Short break

<p>Open <strong>adventofcode.com/2026</strong> and log in with GitHub, Google or Reddit.</p>

<!--
~3 min. Get coffee. Help people log in. Put the leaderboard slide up when they're back.
-->

---
layout: section
color: plum
number: "05"
---

# Advent of Code

A small puzzle a day, until mid-December. Today we solve them together.

---
layout: default
class: plum
---

# What is Advent of Code?

<div class="cc-points" style="--n:3">

<div class="cc-point">
<span class="n">①</span>
<h3>A puzzle a day</h3>
<p class="lead">1–12 December, each in two parts. Days 1–8 are open today.</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>Any language</h3>
<p class="lead">Python, R, Excel if you must. No computer science background needed.</p>
</div>

<div class="cc-point">
<span class="n">③</span>
<h3>Your own input</h3>
<p class="lead">Everyone gets different input, so you can’t copy an answer.</p>
</div>

</div>

<div class="cc-foot">
Made by Eric Wastl. Advent of Code is a registered trademark; puzzles © Advent of Code. We link to them, we don't copy them.
</div>

<!--
~2 min. Puzzles unlock at 06:00 Amsterdam time. Since 2025 there's no global leaderboard and fewer days.
Show the 2026 calendar page live; don't put puzzle text on slides.
-->

---
layout: default
class: plum
---

# How we play today

<div class="grid grid-cols-[1fr_11rem] gap-8 items-start">

<div class="cc-points" style="--n:2">
<div class="cc-point"><span class="n">①</span><h3>Join</h3><p>Scan: the national Coding CAFE leaderboard. The form gives you the code.</p></div>
<div class="cc-point"><span class="n">②</span><h3>Pair up</h3><p>One types, one reads the puzzle. Swap every part.</p></div>
<div class="cc-point"><span class="n">③</span><h3>Day 1 first</h3><p>Done already? Help a neighbour.</p></div>
<div class="cc-point"><span class="n">④</span><h3>Stuck?</h3><p>Ask the room. That's what the café is for.</p></div>
</div>

<img src="/img/aoc-nl-leaderboard-qr.png" alt="QR code: sign up for the Netherlands Coding CAFE Advent of Code leaderboard" style="width: 11rem; height: 11rem; image-rendering: pixelated" />

</div>

<div class="cc-foot">
Starter code in Python and R: <code>advent/</code> in the slides repository.
</div>

<!--
~2 min, then 35 min of puzzles. Walk around. At about 14:20, ask two or three pairs to show their day 1 approach (2 min each):
different languages, different ideas. That's the show-and-tell.
The QR opens the sign-up form of the Netherlands Coding CAFE network's national leaderboard (eScience Center announcement);
the form sends the leaderboard code and adds people to the GitHub discussion forum. Entering the code: Leaderboard → Private Leaderboard.
-->

---
layout: default
class: plum
---

# House rules

<div class="cc-points" style="--n:3">

<div class="cc-point">
<span class="n">①</span>
<h3>No AI today</h3>
<p class="lead">The puzzles are made for humans, and the creator asks us not to use AI for them.</p>
</div>

<div class="cc-point">
<span class="n">②</span>
<h3>Don't publish inputs</h3>
<p class="lead">Share your code, never your <code>input.txt</code> or the puzzle text.</p>
</div>

<div class="cc-point">
<span class="n">③</span>
<h3>Pin it anyway</h3>
<p class="lead"><code>uv init</code> or <code>renv::init()</code> in your Advent of Code folder.</p>
</div>

</div>

<!--
① and ② are from the Advent of Code FAQ (adventofcode.com/2026/about).
③ ties it back to the talk: most puzzles need no packages, but the habit is the point.
The repo's .gitignore already ignores advent/**/input*.txt.
-->

---
layout: default
class: plum
---

# Starter code

<div class="cc-cols">

<div>
<div class="cc-label">Python, standard library only</div>

```bash
cp python/template.py day01.py
python day01.py --example
python day01.py input.txt
```

</div>

<div>
<div class="cc-label">R, base R only</div>

```bash
cp r/template.R day01.R
Rscript day01.R --example
Rscript day01.R input.txt
```

</div>

</div>

<div class="cc-foot">
Paste the example from the puzzle into the template first. The puzzle gives the expected answer, so you'll see <code>ok</code> when you're right.
</div>

<!--
Templates have parse, part1, part2. Example first, then the real input.
-->

---
layout: statement
color: sky
---

# Quick poll: how did it go?

<div class="flex items-center gap-14 mt-2">
<div>
<div style="font-size: 2rem; line-height: 1.2; color: var(--cc-muted)">menti.com</div>
<div style="font-size: 3.6rem; line-height: 1.1; font-weight: 600; color: var(--cc-ink); letter-spacing: 0.02em">7718 8187</div>
<p class="mt-4">A few questions, then we're done.</p>
</div>
<img src="/img/menti-qr.png" alt="QR code for the Mentimeter poll, code 7718 8187" style="width: 14rem; height: 14rem; border-radius: 8px" />
</div>

<!--
~3 min. Confidence pinning dependencies now (1–5), which tool will you try, topics for next year. Export results for the NWO report.
TODO: same Mentimeter code as the opening poll; update both.
-->

---
layout: cover
---

# Your code can still run next year

`requirements.txt` · `uv.lock` · `environment.yml` · `renv.lock`

<div class="meta">
Happy holidays. The Coding Café is part of the LUMC-DCC project on research software training, funded by NWO (500.030.2403).
</div>

<!--
End. Remind: Advent of Code continues daily until mid-December; share code (not inputs) in the Teams channel.
Next session: January, "The code you inherited".
-->
