import re
from datetime import datetime
from typing import Optional

from parsers.base import BaseLogParser
from models import LogEvent


class SyslogParser(BaseLogParser):
    """
    Парсер журналов событий в формате syslog (RFC 3164).
    """

    SYSLOG_PATTERN = re.compile(
        r"""
        ^(?P<timestamp>
            [A-Z][a-z]{2}\s+      # месяц
            \d{1,2}\s+            # день
            \d{2}:\d{2}:\d{2}     # время
        )\s+
        (?P<host>\S+)\s+
        (?P<source>[^:]+):
        \s*
        (?P<message>.*)
        $
        """,
        re.VERBOSE
    )

    MONTHS = {
        "Jan": 1, "Feb": 2, "Mar": 3, "Apr": 4,
        "May": 5, "Jun": 6, "Jul": 7, "Aug": 8,
        "Sep": 9, "Oct": 10, "Nov": 11, "Dec": 12
    }

    def parse_line(self, line: str) -> Optional[LogEvent]:
        """
        Разбирает одну строку syslog.
        """

        match = self.SYSLOG_PATTERN.match(line)
        if not match:
            # fallback: не syslog, считаем обычным текстом
            return LogEvent(
                message=line,
                raw=line
            )

        groups = match.groupdict()

        timestamp = self._parse_syslog_timestamp(groups.get("timestamp"))
        source = groups.get("source")
        message = groups.get("message", "").strip()

        return LogEvent(
            timestamp=timestamp,
            level=None,
            source=source.strip() if source else None,
            message=message,
            raw=line,
            extra={
                "host": groups.get("host")
            }
        )

    def _parse_syslog_timestamp(self, value: str) -> Optional[datetime]:
        """
        Преобразует syslog-время без года в datetime.
        """

        try:
            parts = value.split()
            month = self.MONTHS.get(parts[0])
            day = int(parts[1])
            time_part = parts[2]

            hour, minute, second = map(int, time_part.split(":"))
            year = datetime.now().year

            return datetime(year, month, day, hour, minute, second)
        except Exception:
            return None
