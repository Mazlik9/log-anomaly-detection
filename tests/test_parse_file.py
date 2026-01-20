import tempfile
from parsers.generic_text import GenericTextParser


def test_parse_file_reads_lines():
    content = """\
2024-05-01 12:45:10 INFO Started
ERROR Something went wrong
"""

    with tempfile.NamedTemporaryFile(mode="w+", delete=False) as f:
        f.write(content)
        path = f.name

    parser = GenericTextParser()
    records = parser.parse_file(path)

    assert len(records) == 2
    assert records[0]["message"] == "Started"
    assert records[1]["level"] == "ERROR"
