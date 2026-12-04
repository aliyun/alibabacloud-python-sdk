# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryEntityPortraitRequest(DaraModel):
    def __init__(
        self,
        dimension: str = None,
        lookback_days: int = None,
        need_raw_evidence: bool = None,
        strict_time_filter: bool = None,
        symptom: str = None,
        token_budget: int = None,
    ):
        # Specifies the cognitive dimension to restrict the search. Valid values: user_input, infrastructure, compute, workload, delivery, dependency, security, resilience, and observability.
        self.dimension = dimension
        # The number of days to look back. Default value: 90.
        self.lookback_days = lookback_days
        # Specifies whether to return raw evidence chunks.
        self.need_raw_evidence = need_raw_evidence
        # Specifies whether to truncate results by time. If set to true, results are truncated by time. By default, only time-based sorting and weighting are applied.
        self.strict_time_filter = strict_time_filter
        # The observed anomaly or issue to verify.
        # 
        # This parameter is required.
        self.symptom = symptom
        # The token budget for the evidence text. Default value: 1500.
        self.token_budget = token_budget

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimension is not None:
            result['dimension'] = self.dimension

        if self.lookback_days is not None:
            result['lookbackDays'] = self.lookback_days

        if self.need_raw_evidence is not None:
            result['needRawEvidence'] = self.need_raw_evidence

        if self.strict_time_filter is not None:
            result['strictTimeFilter'] = self.strict_time_filter

        if self.symptom is not None:
            result['symptom'] = self.symptom

        if self.token_budget is not None:
            result['tokenBudget'] = self.token_budget

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dimension') is not None:
            self.dimension = m.get('dimension')

        if m.get('lookbackDays') is not None:
            self.lookback_days = m.get('lookbackDays')

        if m.get('needRawEvidence') is not None:
            self.need_raw_evidence = m.get('needRawEvidence')

        if m.get('strictTimeFilter') is not None:
            self.strict_time_filter = m.get('strictTimeFilter')

        if m.get('symptom') is not None:
            self.symptom = m.get('symptom')

        if m.get('tokenBudget') is not None:
            self.token_budget = m.get('tokenBudget')

        return self

