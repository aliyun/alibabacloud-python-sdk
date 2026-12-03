# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RemoveThirdAppsRequest(DaraModel):
    def __init__(
        self,
        app_keys: List[str] = None,
        business_channel: str = None,
    ):
        # The list of third-party application identifiers to delete.
        self.app_keys = app_keys
        # The channel.
        self.business_channel = business_channel

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_keys is not None:
            result['AppKeys'] = self.app_keys

        if self.business_channel is not None:
            result['BusinessChannel'] = self.business_channel

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppKeys') is not None:
            self.app_keys = m.get('AppKeys')

        if m.get('BusinessChannel') is not None:
            self.business_channel = m.get('BusinessChannel')

        return self

