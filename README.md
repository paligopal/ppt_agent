## PPT Agent – PowerPoint Generator

This project provides a simple agent-like CLI tool that generates PowerPoint presentations (`.pptx`) from either:

- A structured text outline you provide, or
- An **AI-generated outline** created from a natural-language description using an LLM.

The core idea:
- You provide a title and a text/markdown outline.
- The agent parses the outline into slides and bullet points.
- It outputs a ready-to-open PowerPoint file.

### Features

- Simple command-line interface.
- Generates `.pptx` files using `python-pptx`.
- Supports:
  - Presentation title.
  - Sections and bullet-point slides from a text outline.

### Installation (with `uv`)

1. Make sure you have **Python 3.9+** and have installed **`uv`** (see the official docs: `https://docs.astral.sh/uv/`).
2. Navigate to the project directory:

```bash
cd /Users/gopalpaliwal/Documents/Projects/ppt_agent
```

3. Create a virtual environment managed by `uv` and install dependencies:

```bash
uv sync
```

This will create a `.venv` folder and install all dependencies declared in `pyproject.toml`.

### Usage

There are **two ways** to use the agent.

#### 1. Manual outline mode (no AI)

From the `ppt_agent` directory, run:

```bash
uv run main.py --title "My Presentation" --outline outline.txt --output my_presentation.pptx
```

- **`--title`**: Title for the cover slide.
- **`--outline`**: Path to a plain-text or markdown-like file describing your slides.
- **`--output`**: The filename for the generated PowerPoint (default: `presentation.pptx`).

#### 2. AI outline mode (LLM-generated via Hugging Face Transformers)

In this mode you only provide:
- A **title** for the presentation.
- A **natural language description** of what you want the slides to cover.

The agent will:
- Build a prompt.
- Call a local/hosted Hugging Face model via `transformers`.
- Receive a markdown-like outline as response.
- Save that outline alongside the PPT file.
- Generate the `.pptx` using that outline.

Example:

```bash
uv run main.py \
  --title "LLM-powered Slide Generation" \
  --description "Explain how large language models can help generate presentations. Include sections on benefits, risks, examples, and best practices." \
  --output llm_presentation.pptx
```

You can optionally specify the model name (defaults to `gpt2`):

```bash
uv run main.py \
  --title "My Product Pitch" \
  --description "Startup pitch about an AI-powered slide generator, include problem, solution, market, and roadmap." \
  --model gpt2 \
  --output pitch.pptx
```

> **Note:** AI mode uses Hugging Face `transformers`. By default it loads `gpt2` (which will be downloaded the first time you run it).  
> You can change the model via the `--model` flag or by setting `HF_MODEL_NAME` in `.env`.

#### Outline format

The outline is a simple text file. Example (`outline.txt`):

```text
# Introduction
- What this talk covers
- Why this matters

# Architecture
- High-level design
- Key components

## Details: Component A
- Responsibilities
- Interactions
```

Parsing rules:

- Lines starting with `# ` create a **new main slide**.
- Lines starting with `## ` create a **sub-slide** (treated as a regular slide with that title).
- Lines starting with `- ` become **bullet points** on the current slide.
- Blank lines are ignored.

### Examples

Basic example:

```bash
python main.py \
  --title "AI Agent for PPT Generation" \
  --outline examples/ai_agent_outline.txt \
  --output ai_agent_presentation.pptx
```

### Project structure

- `main.py` – CLI entrypoint for the agent.
- `generator.py` – Logic for parsing outlines and generating PowerPoint files.
- `ai_agent.py` – Uses an LLM to generate a slide outline from your description.
- `pyproject.toml` – Project metadata and dependencies (used by `uv`).

### Notes

- This project focuses on a clean minimal starting point. You can extend it to:
  - Add themes, fonts, and layout customization.
  - Add support for different LLM providers or local models.
  - Build a web UI on top of the generator.

