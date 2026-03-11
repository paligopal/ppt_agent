from __future__ import annotations

from dotenv import load_dotenv
from dataclasses import dataclass
import os

from transformers import pipeline

load_dotenv()

DEFAULT_MODEL = os.getenv("HF_MODEL_NAME", "gpt2")


@dataclass
class AIConfig:
    model: str = DEFAULT_MODEL


_text_gen_pipeline = None


def _get_pipeline(model_name: str):
    global _text_gen_pipeline
    if _text_gen_pipeline is None or getattr(_text_gen_pipeline, "model_name", None) != model_name:
        _text_gen_pipeline = pipeline(
            "text-generation",
            model=model_name,
        )
        # Attach for simple reuse check
        _text_gen_pipeline.model_name = model_name  # type: ignore[attr-defined]
    return _text_gen_pipeline


def build_outline_prompt(title: str, description: str) -> str:
    return (
        "You are an expert presentation designer.\n"
        "Generate a structured outline for a PowerPoint presentation.\n\n"
        f"Title of the presentation:\n{title}\n\n"
        "Additional description / requirements:\n"
        f"{description}\n\n"
        "Output ONLY a markdown-like outline using this strict format:\n"
        "- Use lines starting with '# ' for main slides.\n"
        "- Use lines starting with '## ' for optional sub-slides.\n"
        "- Use lines starting with '- ' for bullet points under the current slide.\n"
        "- Do NOT include any other commentary or formatting.\n\n"
        "Example format:\n"
        "# Slide One Title\n"
        "- Bullet point 1\n"
        "- Bullet point 2\n\n"
        "# Slide Two Title\n"
        "- Another bullet\n"
        "- More details\n"
    )


def generate_outline_with_llm(
    title: str,
    description: str,
    config: AIConfig | None = None,
) -> str:
    """
    Call the LLM to generate a slide outline in the markdown format
    expected by the presentation generator.
    """
    if config is None:
        config = AIConfig()

    prompt = build_outline_prompt(title=title, description=description)
    generator = _get_pipeline(config.model)

    outputs = generator(
        prompt,
        max_new_tokens=4096,
        do_sample=True,
        temperature=0.7,
        pad_token_id=generator.tokenizer.eos_token_id,
    )

    text = outputs[0]["generated_text"]
    # Remove the prompt prefix so we only keep the model's continuation
    if text.startswith(prompt):
        text = text[len(prompt) :]
    return text.strip()

