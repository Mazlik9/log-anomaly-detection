import re
from typing import Optional

from parsers.base import BaseLogParser
from models import LogEvent


class GenericTextParser(BaseLogParser):
    """
    Универсальный парсер произвольных текстовых логов.
    Используется как базовый и fallback-парсер.
    """

    LOG_PATTERN = re.compile(
        r"""
        ^\s*
        (?:(?P<timestamp>\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2})\s+)?   # timestamp
        (?:(?P<level>DEBUG|INFO|WARNING|ERROR|CRITICAL)\s+)?          # level
        (?P<message>.*)                                               # message
        $
        """,
        re.VERBOSE | re.IGNORECASE
    )

    def parse_line(self, line: str) -> Optional[LogEvent]:
        """
        Разбирает одну строку текстового лога.
        """

        match = self.LOG_PATTERN.match(line)
        if not match:
            # fallback: считаем всю строку сообщением
            return LogEvent(
                message=line,
                raw=line
            )

        groups = match.groupdict()

        timestamp = self._safe_parse_timestamp(groups.get("timestamp"))

        level = groups.get("level")
        if level:
            level = level.upper()

        message = groups.get("message", "").strip()

        return LogEvent(
            timestamp=timestamp,
            level=level,
            source=None,
            message=message,
            raw=line
        )
