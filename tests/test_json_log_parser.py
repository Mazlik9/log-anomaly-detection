from parsers import JsonLogParser


def test_json_parser_full_record():
    parser = JsonLogParser()
    line = (
        '{"timestamp":"2024-05-01T12:45:10",'
        '"level":"error",'
        '"service":"auth",'
        '"message":"Connection failed"}'
    )

    record = parser.parse_line(line)

    assert record["level"] == "ERROR"
    assert record["source"] == "auth"
    assert record["message"] == "Connection failed"
    assert record["timestamp"] is not None


def test_json_parser_different_keys():
    parser = JsonLogParser()
    line = '{"time":"2024-05-01 12:45:11","severity":"info","msg":"Started"}'

    record = parser.parse_line(line)

    assert record["level"] == "INFO"
    assert record["message"] == "Started"


def test_json_parser_invalid_json():
    parser = JsonLogParser()
    line = "this is not json"

    record = parser.parse_line(line)

    assert record["message"] == line
    assert record["timestamp"] is None
