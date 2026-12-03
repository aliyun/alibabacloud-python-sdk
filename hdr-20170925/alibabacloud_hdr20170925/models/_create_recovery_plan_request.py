# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRecoveryPlanRequest(DaraModel):
    def __init__(
        self,
        content: str = None,
        direction: str = None,
        name: str = None,
        site_pair_id: str = None,
    ):
        # The details of the recovery plan.
        self.content = content
        # The direction of the recovery plan. Valid value: **forward**.
        self.direction = direction
        # The name of the recovery plan.
        self.name = name
        # The site pair ID.
        self.site_pair_id = site_pair_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.name is not None:
            result['Name'] = self.name

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

