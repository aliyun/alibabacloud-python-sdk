# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetStorageSuggestionEstimateSummaryRequest(DaraModel):
    def __init__(
        self,
        day_to_long_term: int = None,
        day_to_low_frequency: int = None,
        region: str = None,
        tenant_id: str = None,
    ):
        # The number of days of inactivity before data is transitioned to long-term storage. A value of -1 indicates that this rule is disabled. At least one rule must be enabled for estimation.
        # 
        # This parameter is required.
        self.day_to_long_term = day_to_long_term
        # The number of days of inactivity before data is transitioned to infrequent access storage. A value of -1 indicates that this rule is disabled. If both rules are enabled, the long-term threshold must be greater than the infrequent access threshold.
        # 
        # This parameter is required.
        self.day_to_low_frequency = day_to_low_frequency
        # The MaxCompute region ID. If omitted, the region in the request context is used.
        self.region = region
        # The MaxCompute tenant ID. If omitted, the tenant in the request context is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.day_to_long_term is not None:
            result['dayToLongTerm'] = self.day_to_long_term

        if self.day_to_low_frequency is not None:
            result['dayToLowFrequency'] = self.day_to_low_frequency

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dayToLongTerm') is not None:
            self.day_to_long_term = m.get('dayToLongTerm')

        if m.get('dayToLowFrequency') is not None:
            self.day_to_low_frequency = m.get('dayToLowFrequency')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

