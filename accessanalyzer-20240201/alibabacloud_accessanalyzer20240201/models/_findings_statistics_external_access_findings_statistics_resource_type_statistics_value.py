# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FindingsStatisticsExternalAccessFindingsStatisticsResourceTypeStatisticsValue(DaraModel):
    def __init__(
        self,
        total_active_cross_account: int = None,
        total_active_public: int = None,
    ):
        # The number of active findings with external access for the resource type.
        self.total_active_cross_account = total_active_cross_account
        # The number of active findings with public access for the resource type.
        self.total_active_public = total_active_public

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.total_active_cross_account is not None:
            result['TotalActiveCrossAccount'] = self.total_active_cross_account

        if self.total_active_public is not None:
            result['TotalActivePublic'] = self.total_active_public

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TotalActiveCrossAccount') is not None:
            self.total_active_cross_account = m.get('TotalActiveCrossAccount')

        if m.get('TotalActivePublic') is not None:
            self.total_active_public = m.get('TotalActivePublic')

        return self

