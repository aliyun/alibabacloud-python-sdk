# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CheckRamRoleRequest(DaraModel):
    def __init__(
        self,
        check: str = None,
    ):
        # The check mode flag. Pass this query parameter to select the role check operation.
        self.check = check

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check is not None:
            result['check'] = self.check

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('check') is not None:
            self.check = m.get('check')

        return self

