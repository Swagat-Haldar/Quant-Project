# alerts/alert_models.py

from dataclasses import dataclass
from datetime import datetime


@dataclass
class AlertRule:
    """
    Defines a single alert rule.
    """
    name: str
    metric: str
    operator: str
    threshold: float
    enabled: bool = True


@dataclass
class AlertEvent:
    """
    Represents a triggered alert event.
    """
    rule_name: str
    metric: str
    value: float
    threshold: float
    timestamp: datetime
