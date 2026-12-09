# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetGymRequest(DaraModel):
    def __init__(
        self,
        include_assets: bool = None,
    ):
        # Specifies whether to read the OSS snapshot and return gym.assets. Default value: false, which indicates that only metadata is read.
        self.include_assets = include_assets

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.include_assets is not None:
            result['includeAssets'] = self.include_assets

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('includeAssets') is not None:
            self.include_assets = m.get('includeAssets')

        return self

