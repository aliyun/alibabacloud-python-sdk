# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAccessControlSettingsResponseBody(DaraModel):
    def __init__(
        self,
        can_manage: bool = None,
        catalog_visibility_enabled: bool = None,
    ):
        # Indicates whether the current caller has permissions to update the tenant access control settings. Valid values:
        # - true: The caller has permissions to update the settings.
        # - false: The caller does not have permissions to update the settings.
        self.can_manage = can_manage
        # Indicates whether catalog visibility control is enabled. Valid values:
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
        if self.can_manage is not None:
            result['canManage'] = self.can_manage

        if self.catalog_visibility_enabled is not None:
            result['catalogVisibilityEnabled'] = self.catalog_visibility_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('canManage') is not None:
            self.can_manage = m.get('canManage')

        if m.get('catalogVisibilityEnabled') is not None:
            self.catalog_visibility_enabled = m.get('catalogVisibilityEnabled')

        return self

