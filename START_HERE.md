# Start Here

This repo is ready to try for Levels 0 and 1.

You will build a National Parks Field Guide assistant in small steps. The first two levels prove the basic workflow:

- Level 0: call the National Park Service API and display real park data
- Level 1: send park text to an LLM for summary, rewrite, classification, and extraction

## Fast Path

Use Python 3.11 or newer. Levels 0 and 1 run without Docker. See the [weekly sequence](genai_curriculum.md#weekly-sequence) for the full eight-week plan.

If you already have a checkout, open a terminal in its root. Otherwise, run these commands first.

```bash
git clone https://github.com/FrozenScorch/vector-park-learning.git
cd vector-park-learning
```

Choose the commands for your platform. Both versions keep any existing `.env` file.

### macOS or Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
test -e .env || cp .env.example .env
```

### Windows PowerShell

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

### Configure API keys

Keep real keys out of chat and version control. Rotate any key already shared in a chat or document.

Edit `.env` with:

```bash
NPS_API_KEY=your-nps-key
LLM_PROVIDER=nvidia
LLM_MODEL=google/gemma-4-31b-it
NVIDIA_API_KEY=your-nvidia-api-key
```

Then run:

```bash
python levels/level0_first_nps_call.py --park-code yell
python levels/level1_generic_inference.py --mode summarize --park-code yell
python evals/level1_smoke_eval.py
```

## UI Path

```bash
chainlit run levels/level0_chainlit_nps.py
```

Then:

```bash
chainlit run levels/level1_chainlit_vB.py
```

Open [http://localhost:8000](http://localhost:8000).

The Level 1 UI includes a prompt playground: you can see the exact prompt being sent at each step, customize prompts with pipe syntax (`summarize yell | Your custom prompt`), compare 3 different prompts side-by-side (`compare yell`), and view all default templates (`prompts`).

## Notebook Path

Notebooks are companion walkthroughs. They explain the code, but the runnable source of truth stays in `levels/`.

```bash
pip install -r requirements-notebooks.txt
jupyter lab
```

Open:

- `notebooks/101/00_setup_and_api.ipynb`
- `notebooks/101/01_generic_inference.ipynb`

## Learning Loop

Use Codex or Claude Code, but keep the loop intentional:

```text
Orient -> Ask -> Inspect -> Run -> Evaluate -> Explain
```

Main docs:

- [README.md](README.md)
- [genai_curriculum.md](genai_curriculum.md)
- [docs/ai_coding_assistant_playbook.md](docs/ai_coding_assistant_playbook.md)
- [docs/spoiler_full_build_prompts.md](docs/spoiler_full_build_prompts.md)
