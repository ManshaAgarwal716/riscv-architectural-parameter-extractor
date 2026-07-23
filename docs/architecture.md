# System Architecture

The extraction pipeline consists of six modular components.

## Pipeline

```
Input Snippet
      │
      ▼
Prompt Loader
      │
      ▼
Groq Extractor
      │
      ▼
Parser
      │
      ▼
Validator
      │
      ▼
YAML Writer
```

## Components

### Prompt Loader

Loads the selected prompt version from the `prompts/` directory.

### Extractor

Sends the prompt and ISA snippet to the Groq API.

### Parser

Converts the LLM response into a Python object.

### Validator

Ensures the generated YAML contains all required fields.

### YAML Writer

Writes validated YAML into the output directory.