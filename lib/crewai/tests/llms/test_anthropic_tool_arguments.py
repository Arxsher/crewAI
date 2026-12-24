from crewai.llms.providers.anthropic.completion import _parse_tool_arguments


def test_parse_tool_arguments_handles_deeply_nested_input() -> None:
    assert _parse_tool_arguments("[" * 10000) == {}


