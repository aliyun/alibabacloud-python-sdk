# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RemoveWaIdsRequest(DaraModel):
    def __init__(
        self,
        business_channel: str = None,
        platform: str = None,
        wa_ids: List[int] = None,
    ):
        # The business channel.
        self.business_channel = business_channel
        # The platform to which the Wuying administrator belongs.
        self.platform = platform
        # The list of IDs of the Wuying administrators to remove.
        # 
        # This parameter is required.
        self.wa_ids = wa_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.wa_ids is not None:
            result['WaIds'] = self.wa_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('WaIds') is not None:
            self.wa_ids = m.get('WaIds')

        return self

