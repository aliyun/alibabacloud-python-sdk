# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeUsersBasicInfoByWyIdRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        wy_ids: List[str] = None,
    ):
        # The Wuying business channel used for the request.
        self.business_channel = business_channel
        # The list of Wuying account IDs to query.
        self.wy_ids = wy_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.wy_ids is not None:
            result['WyIds'] = self.wy_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('WyIds') is not None:
            self.wy_ids = m.get('WyIds')

        return self

