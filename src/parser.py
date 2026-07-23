import yaml


def parse_response(response: str) -> dict:
    response = response.strip()

    if response.startswith("```"):
        lines = response.splitlines()

        if lines and lines[0].startswith("```"):
            lines = lines[1:]

        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]

        response = "\n".join(lines)

    try:
        data = yaml.safe_load(response)

        if isinstance(data, dict):
            return data

    except yaml.YAMLError:
        pass

    return {"parameters": []}