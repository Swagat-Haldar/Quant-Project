# alerts/alert_engine.py

from datetime import datetime
from typing import List
import operator

from alerts.alert_models import AlertRule, AlertEvent


class AlertEngine:
    """
    Rule-based alert evaluation engine.
    """

    OPERATORS = {
        ">": operator.gt,
        "<": operator.lt,
        ">=": operator.ge,
        "<=": operator.le,
        "==": operator.eq,
    }

    def __init__(self):
        self.rules: List[AlertRule] = []
        self.triggered_events: List[AlertEvent] = []

    def add_rule(self, rule: AlertRule):
        """
        Adds a new alert rule.
        """
        self.rules.append(rule)

    def clear_rules(self):
        """
        Removes all alert rules.
        """
        self.rules.clear()

    def evaluate(self, metric_name: str, metric_value: float):
        """
        Evaluates incoming metric against all alert rules.
        """
        for rule in self.rules:
            if not rule.enabled:
                continue

            if rule.metric != metric_name:
                continue

            op_func = self.OPERATORS.get(rule.operator)
            if not op_func:
                continue

            if op_func(metric_value, rule.threshold):
                event = AlertEvent(
                    rule_name=rule.name,
                    metric=metric_name,
                    value=metric_value,
                    threshold=rule.threshold,
                    timestamp=datetime.utcnow(),
                )
                self.triggered_events.append(event)

    def get_recent_events(self, limit: int = 50):
        """
        Returns most recent triggered alerts.
        """
        return self.triggered_events[-limit:]
