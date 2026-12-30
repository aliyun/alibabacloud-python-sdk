# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetPromotionClickDetailRequest(DaraModel):
    def __init__(
        self,
        channel: str = None,
        need_to_decrypt: str = None,
    ):
        # This parameter is required.
        self.channel = channel
        # This parameter is required.
        self.need_to_decrypt = need_to_decrypt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['channel'] = self.channel

        if self.need_to_decrypt is not None:
            result['needToDecrypt'] = self.need_to_decrypt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('needToDecrypt') is not None:
            self.need_to_decrypt = m.get('needToDecrypt')

        return self

