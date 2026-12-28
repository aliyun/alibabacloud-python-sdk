# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListCustomRawEventTopNRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
    ):
        # The maximum number of raw events to return. Default value: 10. If the value exceeds 10, it is treated as 10.
        self.max_results = max_results

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        return self

