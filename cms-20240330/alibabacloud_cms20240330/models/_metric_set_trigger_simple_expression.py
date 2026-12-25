# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MetricSetTriggerSimpleExpression(DaraModel):
    def __init__(
        self,
        abs_deviation: float = None,
        baseline_period: str = None,
        expression_type: str = None,
        max: float = None,
        min: float = None,
        operator: str = None,
        query_name: str = None,
        sensitivity: str = None,
        threshold: float = None,
    ):
        self.abs_deviation = abs_deviation
        self.baseline_period = baseline_period
        self.expression_type = expression_type
        self.max = max
        self.min = min
        self.operator = operator
        self.query_name = query_name
        self.sensitivity = sensitivity
        self.threshold = threshold

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.abs_deviation is not None:
            result['absDeviation'] = self.abs_deviation

        if self.baseline_period is not None:
            result['baselinePeriod'] = self.baseline_period

        if self.expression_type is not None:
            result['expressionType'] = self.expression_type

        if self.max is not None:
            result['max'] = self.max

        if self.min is not None:
            result['min'] = self.min

        if self.operator is not None:
            result['operator'] = self.operator

        if self.query_name is not None:
            result['queryName'] = self.query_name

        if self.sensitivity is not None:
            result['sensitivity'] = self.sensitivity

        if self.threshold is not None:
            result['threshold'] = self.threshold

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('absDeviation') is not None:
            self.abs_deviation = m.get('absDeviation')

        if m.get('baselinePeriod') is not None:
            self.baseline_period = m.get('baselinePeriod')

        if m.get('expressionType') is not None:
            self.expression_type = m.get('expressionType')

        if m.get('max') is not None:
            self.max = m.get('max')

        if m.get('min') is not None:
            self.min = m.get('min')

        if m.get('operator') is not None:
            self.operator = m.get('operator')

        if m.get('queryName') is not None:
            self.query_name = m.get('queryName')

        if m.get('sensitivity') is not None:
            self.sensitivity = m.get('sensitivity')

        if m.get('threshold') is not None:
            self.threshold = m.get('threshold')

        return self

