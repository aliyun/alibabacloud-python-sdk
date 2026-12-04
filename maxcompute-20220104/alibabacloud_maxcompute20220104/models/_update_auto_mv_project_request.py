# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAutoMvProjectRequest(DaraModel):
    def __init__(
        self,
        enable: bool = None,
        storage_size: int = None,
    ):
        # Specifies whether to enable automatic materialized views. Default value: false, which indicates that automatic materialized views are disabled.
        self.enable = enable
        # The storage quota for automatic materialized views, in GB. If this parameter is omitted or set to -1, the existing quota is not adjusted.
        self.storage_size = storage_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable is not None:
            result['enable'] = self.enable

        if self.storage_size is not None:
            result['storageSize'] = self.storage_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('storageSize') is not None:
            self.storage_size = m.get('storageSize')

        return self

