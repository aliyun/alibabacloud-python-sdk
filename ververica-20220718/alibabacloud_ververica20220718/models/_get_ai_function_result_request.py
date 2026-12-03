# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAiFunctionResultRequest(DaraModel):
    def __init__(
        self,
        dt: str = None,
    ):
        # This parameter is required.
        self.dt = dt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dt is not None:
            result['dt'] = self.dt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dt') is not None:
            self.dt = m.get('dt')

        return self

