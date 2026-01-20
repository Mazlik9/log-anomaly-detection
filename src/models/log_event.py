from dataclasses import dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional


@dataclass
class LogEvent:
    """
    Унифицированное представление одного события журнала.
    Используется на всех этапах обработки и анализа логов.
    """
    message: str
    timestamp: Optional[datetime] = None
    level: Optional[str] = None
    source: Optional[str] = None
    raw: Any = None
    extra: Dict[str, Any] = field(default_factory=dict)
