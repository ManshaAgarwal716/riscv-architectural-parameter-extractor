# RISC-V Architectural Parameter Extractor

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![LLM](https://img.shields.io/badge/LLM-Llama%203.3%2070B-orange)

AI-assisted extraction of architectural parameters from **RISC-V ISA specification snippets** into structured YAML using Large Language Models (LLMs).

This project was developed for the **Linux Foundation LFX Mentorship Challenge**, demonstrating prompt engineering, structured information extraction, and iterative evaluation of LLM-generated outputs.

---

## Overview

Technical specifications such as the RISC-V ISA contain numerous architectural parameters embedded within descriptive text. Manually identifying these parameters is time-consuming and error-prone.

This project automates the extraction process by using an LLM to identify architectural parameters and convert them into a structured YAML representation suitable for downstream processing and documentation.

The project also demonstrates an iterative prompt engineering workflow, showing how successive prompt refinements improve extraction quality and output consistency.

---

## Features

- Extracts architectural parameters from RISC-V ISA snippets
- Produces structured YAML output
- Uses Groq-hosted **Llama 3.3 70B Versatile**
- Modular and extensible Python implementation
- YAML parsing and validation
- Iterative prompt engineering experiments
- Experiment documentation for each prompt revision

---

## Architecture

```
                 +------------------+
                 | ISA Text Snippet |
                 +---------+--------+
                           |
                           v
                 +------------------+
                 | Prompt Template  |
                 +---------+--------+
                           |
                           v
                 +------------------+
                 |  Groq LLM API    |
                 | Llama 3.3 70B    |
                 +---------+--------+
                           |
                           v
                 +------------------+
                 | YAML Parser      |
                 +---------+--------+
                           |
                           v
                 +------------------+
                 | Validator        |
                 +---------+--------+
                           |
                           v
                 +------------------+
                 | YAML Output      |
                 +------------------+
```

---

## Repository Structure

```
riscv-architectural-parameter-extractor
│
├── docs/                  # Documentation
├── experiments/           # Prompt engineering experiments
├── input/                 # ISA specification snippets
├── outputs/               # Generated YAML outputs
├── prompts/               # Prompt versions
├── src/                   # Source code
├── tests/                 # Unit tests
│
├── README.md
├── report.md
├── requirements.txt
├── LICENSE
└── .env.example
```

---

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python 3.10+ |
| LLM Provider | Groq |
| Model | Llama 3.3 70B Versatile |
| YAML | PyYAML |
| Environment | python-dotenv |
| Testing | pytest |

---

## Installation

Clone the repository

```bash
git clone https://github.com/ManshaAgarwal716/riscv-architectural-parameter-extractor.git

cd riscv-architectural-parameter-extractor
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate it

Linux/macOS

```bash
source .venv/bin/activate
```

Windows

```powershell
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---
## Quick Start

```bash
git clone https://github.com/ManshaAgarwal716/riscv-architectural-parameter-extractor.git

cd riscv-architectural-parameter-extractor

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

cp .env.example .env

python -m src.main
```

## Configuration

Create a `.env` file in the project root.

```text
GROQ_API_KEY=your_groq_api_key
```

---

## Running the Project

Execute

```bash
python -m src.main
```

Generated YAML files will be saved in the `outputs/` directory.

---

## Example Output

```yaml
parameters:
  - name: cache block size
    description: size of a cache block
    type: integer
    constraints:
      - must be a power-of-two
      - uniform throughout the system
      - implementation-specific
```

---

## Prompt Engineering

Prompt development followed an iterative refinement process.

| Version | Focus |
|----------|-------|
| V1 | Initial extraction prompt |
| V2 | Preserve implementation-specific constraints |
| V3 | Improve YAML formatting consistency |
| Final | Improve parameter type inference and output reliability |

Detailed observations for each iteration are available in the `experiments/` directory.

---

## Results

Across successive prompt iterations the project achieved:

- Improved YAML consistency
- Better preservation of implementation-defined constraints
- More reliable parameter type inference
- Reduced formatting errors

Some semantic ambiguities remain, particularly when distinguishing architectural parameters from ISA encoding fields.

---

## Current Limitations

- Evaluated on a small collection of ISA snippets
- Depends on the quality of LLM responses
- Some encoding fields may still be interpreted as architectural parameters
- No confidence score is generated for extracted parameters

---

## Future Work

- Evaluate multiple LLMs
- Add confidence estimation
- Support larger ISA documents
- Extend extraction to additional processor architectures
- Develop automated benchmarking metrics

---

## Report

A detailed discussion of the methodology, prompt evolution, experimental observations, hallucination analysis, and conclusions is available in [`report.md`](report.md).

---

## License

This project is licensed under the MIT License.

---

## Acknowledgements

- Linux Foundation LFX Mentorship Program
- RISC-V International
- Groq
- PyYAML