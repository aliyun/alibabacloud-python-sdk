# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListIncidentImpactProductsRequest(DaraModel):
    def __init__(
        self,
        incident_id: str = None,
    ):
        # 事件单号
        # 
        # This parameter is required.
        self.incident_id = incident_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.incident_id is not None:
            result['IncidentId'] = self.incident_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IncidentId') is not None:
            self.incident_id = m.get('IncidentId')

        return self

