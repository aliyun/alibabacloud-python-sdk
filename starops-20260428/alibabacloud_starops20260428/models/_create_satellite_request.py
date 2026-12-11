# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSatelliteRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        satellite_name: str = None,
    ):
        # The description of the environment agent. It cannot exceed 1,024 bytes in length and does not support 4-byte characters such as emojis. Default value: an empty string.
        self.description = description
        # The name of the environment agent. It cannot be empty or contain only whitespace characters. It cannot exceed 256 bytes in length and does not support 4-byte characters such as emojis.
        # 
        # This parameter is required.
        self.satellite_name = satellite_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.satellite_name is not None:
            result['satelliteName'] = self.satellite_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('satelliteName') is not None:
            self.satellite_name = m.get('satelliteName')

        return self

