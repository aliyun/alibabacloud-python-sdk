# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class LeadsDetailRequest(DaraModel):
    def __init__(
        self,
        leads_id: int = None,
    ):
        # The lead ID.
        # 
        # This parameter is required.
        self.leads_id = leads_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.leads_id is not None:
            result['LeadsId'] = self.leads_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LeadsId') is not None:
            self.leads_id = m.get('LeadsId')

        return self

