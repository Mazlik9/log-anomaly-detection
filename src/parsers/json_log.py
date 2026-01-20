import json
from typing import Optional, Dict, Any

from parsers.base import BaseLogParser
from models import LogEvent


class JsonLogParser(BaseLogParser):
    """
    Парсер структурированных журналов событий в формате JSON.
    Ожидается, что каждая строка файла является отдельным JSON-объектом.
    """

    FIELD_MAPPING = {
        "timestamp": ["timestamp", "time", "datetime"],
        "level": ["level", "severity", "log_level"],
        "source": ["source", "service", "module", "logger"],
        "message": ["message", "msg", "text"]
    }

    def parse_line(self, line: str) -> Optional[LogEvent]:
        """
        Разбирает одну строку JSON-лога.
        """

        try:
            data = json.loads(line)
        except json.JSONDecodeError:
            # fallback: невалидный JSON — считаем строку текстовым сообщением
            return LogEvent(
                message=line,
                raw=line
            )

        timestamp_raw = self._extract_field(data, self.FIELD_MAPPING["timestamp"])
        level = self._extract_field(data, self.FIELD_MAPPING["level"])
        source = self._extract_field(data, self.FIELD_MAPPING["source"])
        message = self._extract_field(data, self.FIELD_MAPPING["message"])

        timestamp = self._safe_parse_timestamp(timestamp_raw)

        if level is not None:
            level = str(level).upper()

        if message is None:
            message = ""

        return LogEvent(
            timestamp=timestamp,
            level=level,
            source=source,
            message=str(message),
            raw=data,
            extra=data
        )

    @staticmethod
    def _extract_field(data: Dict[str, Any], keys: list) -> Any:
        """
        Извлекает значение поля из JSON по списку возможных ключей.
        """
        for key in keys:
            if key in data:
                return data[key]
        return None
