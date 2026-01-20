from pathlib import Path
from typing import Iterable, List

from parsers import BaseLogParser
from models import LogEvent


class LogPipeline:
    """
    Конвейер обработки логов.
    Инкапсулирует этапы загрузки и парсинга журналов событий.
    """

    def __init__(self, parser: BaseLogParser):
        self.parser = parser

    def process_file(self, file_path: str | Path) -> List[LogEvent]:
        """
        Обрабатывает лог-файл и возвращает список LogEvent.
        """

        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Log file not found: {path}")

        events: List[LogEvent] = []

        with path.open("r", encoding="utf-8", errors="ignore") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue

                event = self.parser.parse_line(line)
                if event:
                    if event.raw is None:
                        event.raw = line
                    events.append(event)

        return events

    def process_lines(self, lines: Iterable[str]) -> List[LogEvent]:
        """
        Обрабатывает набор строк (удобно для тестов и стриминга).
        """

        events: List[LogEvent] = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            event = self.parser.parse_line(line)
            if event:
                if event.raw is None:
                    event.raw = line
                events.append(event)

        return events
