# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAgentUsageOverviewRequest(DaraModel):
    def __init__(
        self,
        group_by: str = None,
        month: str = None,
    ):
        # The stacking dimension. Valid values: source, model, and usage_type. Default value: source.
        self.group_by = group_by
        # The calendar month in YYYY-MM format. If omitted, the current month is queried.
        self.month = month

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_by is not None:
            result['GroupBy'] = self.group_by

        if self.month is not None:
            result['Month'] = self.month

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupBy') is not None:
            self.group_by = m.get('GroupBy')

        if m.get('Month') is not None:
            self.month = m.get('Month')

        return self

