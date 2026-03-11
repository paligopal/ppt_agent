from __future__ import annotations

import argparse
from pathlib import Path

from generator import generate_presentation_from_file
from ai_agent import generate_outline_with_llm, AIConfig


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "PPT Agent – generate PowerPoint presentations either from a text outline "
            "or by asking an LLM to create the outline from your description."
        ),
    )
    parser.add_argument(
        "--title",
        required=True,
        help="Title for the presentation (used on the cover slide).",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--outline",
        dest="outline",
        help="Path to a text/markdown file describing the slides (manual mode).",
    )
    group.add_argument(
        "--description",
        dest="description",
        help=(
            "Natural language description of what the slides should cover. "
            "The agent will call an LLM to generate the outline."
        ),
    )
    parser.add_argument(
        "--output",
        default="presentation.pptx",
        help="Output PowerPoint filename (default: presentation.pptx).",
    )
    parser.add_argument(
        "--model",
        default="gpt2",
        help="Hugging Face model name to use when --description is provided (default: gpt2).",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    if args.outline:
        # Manual mode: use an existing outline file
        outline_path = Path(args.outline)
        if not outline_path.exists():
            parser.error(f"Outline file not found: {outline_path}")

        created = generate_presentation_from_file(
            title=args.title,
            outline_file=outline_path,
            output_path=output_path,
        )
    else:
        # AI mode: generate outline from description via LLM
        if not args.description:
            parser.error("When using AI mode, --description is required.")

        print("Calling LLM to generate outline...")
        config = AIConfig(model=args.model)
        outline_text = generate_outline_with_llm(
            title=args.title,
            description=args.description,
            config=config,
        )

        # Persist outline next to the PPT for transparency/debugging
        outline_path = output_path.with_suffix(".outline.txt")
        outline_path.write_text(outline_text, encoding="utf-8")

        created = generate_presentation_from_file(
            title=args.title,
            outline_file=outline_path,
            output_path=output_path,
        )

    print(f"Generated presentation at: {created}")


if __name__ == "__main__":
    main()

