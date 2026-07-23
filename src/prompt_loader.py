"""
Utilities for loading prompt templates.
"""

from pathlib import Path


def load_prompt(prompt_path: Path) -> str:
    """
    Load a prompt from disk.

    Args:
        prompt_path: Path to the prompt file.

    Returns:
        Prompt as a string.
    """

    if not prompt_path.exists():
        raise FileNotFoundError(
            f"Prompt not found: {prompt_path}"
        )
    
    return prompt_path.read_text(
        encoding="utf-8"
    ).strip()