# AI-Assisted Extraction of Architectural Parameters from RISC-V ISA Specifications

**Linux Foundation LFX Mentorship Challenge**

---

# 1. Introduction

Modern Instruction Set Architecture (ISA) specifications contain a significant amount of implementation-related information embedded within descriptive text. While these documents are written for human readers, many downstream applications—such as documentation generation, architecture analysis, configuration management, and verification—require this information in a structured format.

This project presents an AI-assisted approach for extracting architectural parameters from RISC-V ISA specification snippets and converting them into structured YAML representations.

Instead of relying on handcrafted parsing rules, the system leverages a Large Language Model (LLM) hosted through the Groq API. The project focuses not only on parameter extraction but also on iterative prompt engineering to improve output quality, consistency, and reliability.

---

# 2. Objective

The primary objectives of this project are:

- Extract architectural parameters explicitly mentioned in RISC-V ISA specification snippets.
- Convert extracted information into structured YAML.
- Investigate how prompt engineering affects extraction quality.
- Analyze common model errors and limitations.
- Document the prompt refinement process through multiple experiments.

---

# 3. System Architecture

The extraction pipeline consists of six stages.

```
ISA Specification Snippet
          │
          ▼
Prompt Template
          │
          ▼
Groq API
(Llama 3.3 70B Versatile)
          │
          ▼
YAML Parsing
          │
          ▼
Validation
          │
          ▼
Structured YAML Output
```

Each stage has a clearly defined responsibility:

| Component | Responsibility |
|------------|----------------|
| Prompt Loader | Loads the selected prompt template |
| Extractor | Sends requests to the Groq API |
| Parser | Converts model output into Python objects |
| Validator | Verifies YAML structure and required fields |
| YAML Writer | Saves validated outputs |
| Experiment Runner | Executes prompt engineering experiments |

---

# 4. Model Selection

The project uses the following model:

| Property | Value |
|----------|-------|
| Provider | Groq |
| Model | Llama 3.3 70B Versatile |
| Temperature | 0 |

## Why this model?

The model was selected because it provides:

- Fast inference through Groq's inference engine.
- Strong instruction-following capabilities.
- Reliable structured text generation.
- Good performance for technical documentation tasks.

A temperature of **0** was chosen to minimize randomness and improve output consistency across experiments.

---

# 5. Prompt Engineering

Rather than designing a single prompt, the extraction process was improved through multiple iterations.

Each prompt revision addressed issues observed during previous experiments.

---

## Version 1

The first prompt simply instructed the model to extract architectural parameters and produce YAML.

### Observations

- Generated valid YAML.
- Successfully extracted important parameters.
- Missed several implementation-specific constraints.
- Descriptions were minimal.

---

## Version 2

The second prompt emphasized preserving implementation-specific constraints and clarified what qualifies as an architectural parameter.

### Improvements

- Better preservation of implementation-defined constraints.
- More consistent descriptions.

### Remaining Issues

- Constraints were sometimes returned as comma-separated strings instead of YAML lists.
- CSR encoding fields continued to be interpreted as architectural parameters.

---

## Version 3

The third prompt introduced an explicit YAML template and stricter formatting rules.

### Improvements

- Consistent YAML formatting.
- Constraints correctly represented as YAML lists.
- Better extraction of multiple constraints.

### Remaining Issues

- One experiment incorrectly classified "power-of-two" as a parameter type.
- Semantic ambiguity remained for CSR encoding fields.

---

## Final Prompt

The final prompt refined parameter type inference by:

- Restricting parameter types to standard categories.
- Introducing the `unknown` type for uncertain cases.
- Explicitly preventing constraints from being used as parameter types.

This produced the most reliable outputs among all prompt versions.

---

# 6. Experimental Results

The following table summarizes the evolution of the prompts.

| Prompt | Main Improvement | Remaining Issue |
|----------|-----------------|-----------------|
| V1 | Initial structured extraction | Missed implementation-specific constraints |
| V2 | Preserved implementation-specific constraints | Constraints formatted as strings |
| V3 | Correct YAML structure | Incorrect parameter type assignment |
| Final | Correct parameter types and consistent formatting | CSR encoding fields still interpreted as parameters |

The iterative prompt refinement process significantly improved structural consistency and output quality.

---

# 7. Example Output

Example generated YAML:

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

The final prompt consistently generated well-structured YAML suitable for downstream processing.

---

# 8. Hallucination Analysis

One objective of this project was to observe and mitigate hallucinations during extraction.

Across all experiments, no fabricated architectural parameters were observed.

Instead, the primary challenge was semantic interpretation.

For example, CSR address encoding fields were repeatedly interpreted as architectural parameters even though they primarily describe ISA encoding structures.

Prompt refinement improved formatting consistency and parameter type assignment but could not completely eliminate semantic ambiguities inherent in the specification.

This demonstrates an important limitation of prompt engineering: while prompt design can improve model behavior, it cannot entirely replace domain-specific reasoning or verification.

---

# 9. Limitations

The project has several limitations.

- Evaluation was performed on a limited number of ISA snippets.
- Only a single LLM was evaluated.
- No quantitative evaluation metrics were computed.
- Semantic ambiguities remain difficult to resolve using prompting alone.
- Validation focuses on structural correctness rather than semantic correctness.

These limitations provide opportunities for future improvements.

---

# 10. Future Work

Possible extensions include:

- Evaluation across additional RISC-V specification chapters.
- Comparison of multiple LLMs.
- Confidence estimation for extracted parameters.
- Hybrid extraction combining rule-based methods with LLM reasoning.
- Automatic benchmarking against manually annotated datasets.
- Support for additional ISA specifications such as ARM and x86.

---

# 11. Conclusion

This project demonstrates that Large Language Models can effectively extract architectural parameters from technical specification documents and represent them as structured YAML.

An iterative prompt engineering approach significantly improved output quality by increasing formatting consistency, preserving implementation-specific constraints, and improving parameter type inference.

Although semantic ambiguities remain for certain specification constructs, the final system provides a practical and extensible foundation for AI-assisted information extraction from ISA documentation.

The experiments also highlight the importance of systematic prompt refinement and careful evaluation when applying LLMs to structured extraction tasks.

---

# References

1. RISC-V Privileged Architecture Specification.
2. Groq API Documentation.
3. YAML Specification.
4. Linux Foundation LFX Mentorship Challenge Documentation.