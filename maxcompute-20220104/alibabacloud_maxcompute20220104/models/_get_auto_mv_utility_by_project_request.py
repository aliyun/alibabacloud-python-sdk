# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAutoMvUtilityByProjectRequest(DaraModel):
    def __init__(
        self,
        from_: str = None,
        to: str = None,
    ):
        # The start date of the statistical period in the yyyyMMdd format. This date is inclusive.
        # 
        # This parameter is required.
        self.from_ = from_
        # The end date of the statistical period in the yyyyMMdd format. This date is inclusive and must not be earlier than from.
        # 
        # This parameter is required.
        self.to = to

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.from_ is not None:
            result['from'] = self.from_

        if self.to is not None:
            result['to'] = self.to

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('from') is not None:
            self.from_ = m.get('from')

        if m.get('to') is not None:
            self.to = m.get('to')

        return self

