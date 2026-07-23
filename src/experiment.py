import time

from src.config import (
    INPUT_DIR,
    OUTPUTS_DIR,
    PROMPTS_DIR,
    MODEL_NAME
)
from src.extractor import ParameterExtractor
from src.logger import info, success
from src.metadata import save_metadata
from src.parser import parse_response
from src.prompt_loader import load_prompt
from src.validator import validate
from src.yaml_writer import save_yaml


class Experiment:
    def __init__(self):
        self.extractor = ParameterExtractor()

    def run(self, prompt_file: str, version: str):
        info(f"Running {version}")

        prompt = load_prompt(PROMPTS_DIR / prompt_file)

        snippets = [
            ("snippet_01_cache_blocks.txt", "snippet1.yaml"),
            ("snippet_02_csrs.txt", "snippet2.yaml"),
        ]

        output_dir = OUTPUTS_DIR / version
        metadata_dir = OUTPUTS_DIR / "metadata"

        for input_file, output_file in snippets:
            snippet = (INPUT_DIR / input_file).read_text(
                encoding="utf-8"
            )

            start = time.perf_counter()

            response = self.extractor.extract(
                prompt,
                snippet
            )

            duration = time.perf_counter() - start

            parsed = parse_response(response)
            validated = validate(parsed)

            save_yaml(
                validated,
                output_dir / output_file
            )

            save_metadata(
                version=version,
                model=MODEL_NAME,
                prompt=prompt_file,
                snippet=input_file.replace(".txt", ""),
                duration=duration,
                output_dir=metadata_dir,
            )

            success(f"{version} | {output_file}")