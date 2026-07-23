from src.parser import parse_response


def test_parser_returns_dictionary():
    response = """
parameters:
  - name: cache block size
    description: Size of cache block
    type: integer
    constraints:
      - power-of-two
"""

    result = parse_response(response)

    assert isinstance(result, dict)
    assert "parameters" in result