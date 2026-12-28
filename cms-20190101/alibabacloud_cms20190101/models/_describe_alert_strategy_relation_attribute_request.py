# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAlertStrategyRelationAttributeRequest(DaraModel):
    def __init__(
        self,
        alert_name: str = None,
        region_id: str = None,
    ):
        # The name of the alert rule for which to query the association.
        self.alert_name = alert_name
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.alert_name is not None:
            result['AlertName'] = self.alert_name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertName') is not None:
            self.alert_name = m.get('AlertName')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

