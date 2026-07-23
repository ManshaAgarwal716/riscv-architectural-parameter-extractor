def validate(data: dict) -> dict:
    if not isinstance(data, dict):
        return {"parameters": []}

    parameters = data.get("parameters", [])

    if not isinstance(parameters, list):
        return {"parameters": []}

    validated = []
    seen = set()

    for parameter in parameters:
        if not isinstance(parameter, dict):
            continue

        name = parameter.get("name", "").strip()
        description = parameter.get("description", "").strip()
        param_type = parameter.get("type", "").strip()
        constraints = parameter.get("constraints", [])

        if not (name and description and param_type):
            continue

        if name in seen:
            continue

        if not isinstance(constraints, list):
            constraints = []

        validated.append({
            "name": name,
            "description": description,
            "type": param_type,
            "constraints": constraints
        })

        seen.add(name)

    return {"parameters": validated}