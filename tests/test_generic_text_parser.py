from src.parsers.generic_text import GenericTextParser


def test_generic_parser_full_line():
    parser = GenericTextParser()
    line = "2024-05-01 12:45:10 ERROR Connection failed"

    record = parser.parse_line(line)

    assert record["message"] == "Connection failed"
    assert record["level"] == "ERROR"
    assert record["timestamp"] is not None


def test_generic_parser_without_timestamp():
    parser = GenericTextParser()
    line = "INFO Service started"

    record = parser.parse_line(line)

    assert record["level"] == "INFO"
    assert record["timestamp"] is None
    assert record["message"] == "Service started"


def test_generic_parser_plain_text():
    parser = GenericTextParser()
    line = "Unexpected shutdown occurred"

    record = parser.parse_line(line)

    assert record["level"] is None
    assert record["timestamp"] is None
    assert record["message"] == line
