# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CleanRoomAnalysisParameter(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        name: str = None,
        type: str = None,
    ):
        # The default value of the parameter. This value is optional, can be up to 4,096 characters in length, and must meet the format requirements of the corresponding data type. If omitted, the parameter must be explicitly provided when running the analysis.
        self.default_value = default_value
        # The parameter name. It must be unique within the same analysis and match the pattern [A-Za-z_][A-Za-z0-9_]{0,63}.
        self.name = name
        # The data type of the parameter. Valid values: STRING, INT, BIGINT, DOUBLE, and BOOLEAN.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_value is not None:
            result['defaultValue'] = self.default_value

        if self.name is not None:
            result['name'] = self.name

        if self.type is not None:
            result['type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('defaultValue') is not None:
            self.default_value = m.get('defaultValue')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('type') is not None:
            self.type = m.get('type')

        return self

