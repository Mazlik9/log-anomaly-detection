from abc import ABC, abstractmethod
from datetime import datetime
from typing import List, Optional

from models import LogEvent


class BaseLogParser(ABC):
    """
    Абстрактный базовый класс для парсеров журналов событий.
    Все парсеры обязаны возвращать LogEvent.
    """

    def parse_file(self, file_path: str) -> List[LogEvent]:
        """
        Разбирает лог-файл построчно.

        :param file_path: путь к файлу журнала
        :return: список LogEvent
        """
        events: List[LogEvent] = []

        with open(file_path, "r", encoding="utf-8", errors="ignore") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                event = self.parse_line(line)
                if event:
                    # гарантируем наличие raw
                    if event.raw is None:
                        event.raw = line

                    events.append(event)

        return events

    @abstractmethod
    def parse_line(self, line: str) -> Optional[LogEvent]:
        """
        Разбирает одну строку лога.

        :param line: строка журнала событий
        :return: LogEvent или None
        """
        pass

    def _safe_parse_timestamp(self, value) -> Optional[datetime]:
        """
        Преобразует значение времени к datetime.
        В случае ошибки возвращает None.
        """
        if value is None:
            return None

        if isinstance(value, datetime):
            return value

        for fmt in self.get_timestamp_formats():
            try:
                return datetime.strptime(value, fmt)
            except (ValueError, TypeError):
                continue

        return None

    def get_timestamp_formats(self) -> List[str]:
        """
        Список поддерживаемых форматов временных меток.
        Может быть переопределен в дочерних классах.
        """
        return [
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%dT%H:%M:%S",
            "%d/%m/%Y %H:%M:%S"
        ]
