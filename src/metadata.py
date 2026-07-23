from datetime import datetime
from pathlib import Path
import yaml


def save_metadata(
    version: str,
    model: str,
    prompt: str,
    snippet: str,
    duration: float,
    output_dir: Path
):
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    metadata = {
        "timestamp": datetime.now().isoformat(),
        "version": version,
        "model": model,
        "prompt": prompt,
        "snippet": snippet,
        "duration_seconds": round(duration, 3)
    }

    with open(
        output_dir / f"{snippet}.yaml",
        "w",
        encoding="utf-8"
    ) as f:
        yaml.safe_dump(
            metadata,
            f,
            sort_keys=False
        )