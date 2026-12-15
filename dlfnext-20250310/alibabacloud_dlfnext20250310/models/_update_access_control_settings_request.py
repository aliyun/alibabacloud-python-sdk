# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAccessControlSettingsRequest(DaraModel):
    def __init__(
        self,
        catalog_visibility_enabled: bool = None,
    ):
        # Specifies whether Catalog visibility control is enabled. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.catalog_visibility_enabled = catalog_visibility_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.catalog_visibility_enabled is not None:
            result['catalogVisibilityEnabled'] = self.catalog_visibility_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('catalogVisibilityEnabled') is not None:
            self.catalog_visibility_enabled = m.get('catalogVisibilityEnabled')

        return self

