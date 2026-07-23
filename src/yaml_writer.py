"""
Utilities for saving YAML outputs.
"""

from pathlib import Path
import yaml


def save_yaml(data: dict, output_path: Path):
    """
    Save dictionary as YAML.

    Args:
        data: Parsed YAML dictionary.
        output_path: Destination path.
    """

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        output_path,
        "w",
        encoding="utf-8",
    ) as file:

        yaml.safe_dump(
            data,
            file,
            sort_keys=False,
            allow_unicode=True,
        )