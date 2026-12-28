# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ActiveContactChannelRequest(DaraModel):
    def __init__(
        self,
        active_code: str = None,
        channel: str = None,
        region_id: str = None,
    ):
        # The verification code used to activate the alert notification method.
        # 
        # This parameter is required.
        self.active_code = active_code
        # The site identifier included in the activation link. `OFFICIAL` indicates the Chinese site, `SIN` indicates the Singapore site, and `JP` indicates the Japan site.
        # 
        # This parameter is required.
        self.channel = channel
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.active_code is not None:
            result['ActiveCode'] = self.active_code

        if self.channel is not None:
            result['Channel'] = self.channel

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActiveCode') is not None:
            self.active_code = m.get('ActiveCode')

        if m.get('Channel') is not None:
            self.channel = m.get('Channel')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

