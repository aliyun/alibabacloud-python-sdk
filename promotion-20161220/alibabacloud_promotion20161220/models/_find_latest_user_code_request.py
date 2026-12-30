# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FindLatestUserCodeRequest(DaraModel):
    def __init__(
        self,
        aliuid: int = None,
        definition_code: str = None,
    ):
        # This parameter is required.
        self.aliuid = aliuid
        # This parameter is required.
        self.definition_code = definition_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aliuid is not None:
            result['aliuid'] = self.aliuid

        if self.definition_code is not None:
            result['definitionCode'] = self.definition_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aliuid') is not None:
            self.aliuid = m.get('aliuid')

        if m.get('definitionCode') is not None:
            self.definition_code = m.get('definitionCode')

        return self

