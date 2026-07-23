# Final Experiment

## Objective

Produce the most reliable extraction by incorporating the improvements identified throughout the prompt engineering process.

---

## Final Prompt Improvements

The final prompt combined the refinements from all previous iterations:

- Explicit YAML output schema.
- `constraints` always represented as a YAML list.
- Preservation of implementation-defined or implementation-specific constraints.
- Clear guidance for parameter type inference.
- Instruction to use `unknown` when the type cannot be confidently inferred.
- Requirement to return only valid YAML.

---

## Results

### Snippet 1 – Cache Blocks

The model successfully extracted the architectural parameter:

- cache block size

The generated output correctly identified:

- `type` as `integer`
- constraints as a YAML list
- implementation-specific information
- power-of-two requirement
- system-wide uniformity requirement

Compared to previous iterations, the incorrect assignment of `power-of-two` as the parameter type was resolved.

### Snippet 2 – CSR Encoding

The model extracted the CSR encoding fields with detailed descriptions and correctly formatted constraints.

The output remained structurally valid and consistent across all extracted parameters.

---

## Comparison with Previous Experiments

| Version | Main Improvement | Remaining Issue |
|----------|------------------|-----------------|
| V1 | Baseline structured extraction | Missed implementation-specific constraints |
| V2 | Preserved implementation-specific constraints | Constraints formatted as strings instead of YAML lists |
| V3 | Correct YAML structure and richer constraints | Incorrectly used constraints as parameter types |
| Final | Correct type assignment and consistent YAML formatting | CSR encoding fields are still interpreted as architectural parameters |

---

## Hallucination Analysis

No fabricated architectural parameters were observed during any experiment.

The primary challenge was semantic interpretation rather than hallucination. In particular, CSR address encoding fields continued to be interpreted as architectural parameters. This behavior is likely due to ambiguity in the ISA specification and illustrates the limitations of prompt engineering when extracting information from highly technical documents.

Prompt refinement improved output consistency and reduced formatting and type assignment errors but could not completely eliminate interpretation ambiguities.

---

## Overall Conclusion

The iterative prompt engineering process substantially improved the quality of the extracted outputs. Across successive prompt versions, the model became more consistent in producing valid YAML, preserving implementation-specific constraints, and assigning appropriate parameter types.

The final prompt produced the most reliable and consistent results while maintaining the required schema, demonstrating the effectiveness of iterative prompt refinement for structured information extraction from RISC-V ISA specification snippets.