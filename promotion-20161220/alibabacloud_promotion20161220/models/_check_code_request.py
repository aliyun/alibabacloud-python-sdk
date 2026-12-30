# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CheckCodeRequest(DaraModel):
    def __init__(
        self,
        aliuid: int = None,
        code: str = None,
    ):
        # This parameter is required.
        self.aliuid = aliuid
        # This parameter is required.
        self.code = code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliuid is not None:
            result['aliuid'] = self.aliuid

        if self.code is not None:
            result['code'] = self.code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aliuid') is not None:
            self.aliuid = m.get('aliuid')

        if m.get('code') is not None:
            self.code = m.get('code')

        return self

