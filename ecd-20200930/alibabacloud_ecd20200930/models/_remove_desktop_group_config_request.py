# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveDesktopGroupConfigRequest(DaraModel):
    def __init__(
        self,
        config_name: str = None,
        desktop_group_id: str = None,
    ):
        # The name of the cloud desktop group configuration to remove.
        self.config_name = config_name
        # The ID of the cloud desktop group.
        self.desktop_group_id = desktop_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config_name is not None:
            result['ConfigName'] = self.config_name

        if self.desktop_group_id is not None:
            result['DesktopGroupId'] = self.desktop_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ConfigName') is not None:
            self.config_name = m.get('ConfigName')

        if m.get('DesktopGroupId') is not None:
            self.desktop_group_id = m.get('DesktopGroupId')

        return self

