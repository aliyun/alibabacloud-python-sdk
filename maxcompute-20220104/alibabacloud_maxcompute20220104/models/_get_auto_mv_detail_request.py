# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAutoMvDetailRequest(DaraModel):
    def __init__(
        self,
        schema: str = None,
    ):
        # The schema to which the view belongs. Default value: default. This parameter is not used for filtering because the current detail query matches by project and name.
        self.schema = schema

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.schema is not None:
            result['schema'] = self.schema

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('schema') is not None:
            self.schema = m.get('schema')

        return self

