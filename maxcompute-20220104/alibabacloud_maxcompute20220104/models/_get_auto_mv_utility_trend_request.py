# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAutoMvUtilityTrendRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        is_accumulate: bool = None,
        to: str = None,
        type: str = None,
    ):
        # The start date of the statistical period in yyyyMMdd format. The specified date is included.
        # 
        # This parameter is required.
        self.from_ = from_
        # Specifies whether to display cumulative metrics. Daily values are always returned for costStorage. Default value: false.
        self.is_accumulate = is_accumulate
        # The end date of the statistical period in yyyyMMdd format. The specified date is included and must not be earlier than from.
        # 
        # This parameter is required.
        self.to = to
        # The trend metric. Valid values:
        # - count: the number of hits.
        # - savedCu: the saved compute units (CUs).
        # - savedCalculation: the saved computation volume.
        # - savedTime: the saved duration.
        # - costStorage: the occupied storage capacity.
        # - savedBill: the saved computation costs.
        # Default value: count.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['from'] = self.from_

        if self.is_accumulate is not None:
            result['isAccumulate'] = self.is_accumulate

        if self.to is not None:
            result['to'] = self.to

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('isAccumulate') is not None:
            self.is_accumulate = m.get('isAccumulate')

        if m.get('to') is not None:
            self.to = m.get('to')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

