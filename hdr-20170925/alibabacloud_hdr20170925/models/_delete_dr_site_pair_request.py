# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteDrSitePairRequest(DaraModel):
    def __init__(
        self,
        site_pair_id: str = None,
    ):
        # The ID of the site pair.
        # 
        # This parameter is required.
        self.site_pair_id = site_pair_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        return self

