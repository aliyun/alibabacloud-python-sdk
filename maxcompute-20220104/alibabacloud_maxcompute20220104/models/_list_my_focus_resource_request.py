# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListMyFocusResourceRequest(DaraModel):
    def __init__(
        self,
        res_types: List[str] = None,
    ):
        # Filters the results by the specified resource types. If this parameter is omitted, all watched resources of the current caller are queried.
        self.res_types = res_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.res_types is not None:
            result['resTypes'] = self.res_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resTypes') is not None:
            self.res_types = m.get('resTypes')

        return self

