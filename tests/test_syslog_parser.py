from parsers import SyslogParser


def test_syslog_parser_valid_line():
    parser = SyslogParser()
    line = "May  1 12:45:10 server1 sshd[1234]: Failed password"

    record = parser.parse_line(line)

    assert record["source"] == "sshd[1234]"
    assert record["message"] == "Failed password"
    assert record["timestamp"] is not None
    assert record["level"] is None


def test_syslog_parser_invalid_line():
    parser = SyslogParser()
    line = "Some random log entry"

    record = parser.parse_line(line)

    assert record["message"] == line
    assert record["timestamp"] is None
