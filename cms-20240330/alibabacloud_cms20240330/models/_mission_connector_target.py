# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MissionConnectorTarget(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        id: str = None,
        target_type: str = None,
    ):
        # The display name of the IM contact or group.
        self.display_name = display_name
        # The case-sensitive ID of the IM contact or group.
        self.id = id
        # The recipient type. Valid values: user for a user, and group for a group.
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.id is not None:
            result['id'] = self.id

        if self.target_type is not None:
            result['targetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('targetType') is not None:
            self.target_type = m.get('targetType')

        return self

