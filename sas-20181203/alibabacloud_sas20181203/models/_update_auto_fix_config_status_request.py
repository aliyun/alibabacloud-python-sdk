# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAutoFixConfigStatusRequest(DaraModel):
    def __init__(
        self,
        config_id: str = None,
        enable: int = None,
    ):
        # The resource ID (UUID string) of the automatic fix configuration. You can obtain this ID from the return value after a successful call to AddOrUpdateAutoFixConfig. If the configuration does not exist, the configNotExist error is returned.
        # 
        # This parameter is required.
        self.config_id = config_id
        # Specifies whether to enable the automatic fix configuration. Valid values:
        # - **0**: Disabled.
        # - **1**: Enabled.
        # 
        # This parameter is required.
        self.enable = enable

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_id is not None:
            result['ConfigId'] = self.config_id

        if self.enable is not None:
            result['Enable'] = self.enable

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigId') is not None:
            self.config_id = m.get('ConfigId')

        if m.get('Enable') is not None:
            self.enable = m.get('Enable')

        return self

