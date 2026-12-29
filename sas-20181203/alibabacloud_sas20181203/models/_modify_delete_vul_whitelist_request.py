# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDeleteVulWhitelistRequest(DaraModel):
    def __init__(
        self,
        whitelist: str = None,
    ):
        # The vulnerability whitelist entries to remove. The value of this parameter is in JSON format.
        self.whitelist = whitelist

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.whitelist is not None:
            result['Whitelist'] = self.whitelist

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Whitelist') is not None:
            self.whitelist = m.get('Whitelist')

        return self

