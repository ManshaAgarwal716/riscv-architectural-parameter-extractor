from src.validator import validate


def test_validate_accepts_valid_parameter():
    data = {
        "parameters": [
            {
                "name": "cache block size",
                "description": "Size of a cache block",
                "type": "integer",
                "constraints": ["power-of-two"]
            }
        ]
    }

    result = validate(data)

    assert len(result["parameters"]) == 1
    assert result["parameters"][0]["name"] == "cache block size"


def test_validate_rejects_missing_name():
    data = {
        "parameters": [
            {
                "name": "",
                "description": "desc",
                "type": "integer",
                "constraints": []
            }
        ]
    }

    result = validate(data)

    assert result["parameters"] == []