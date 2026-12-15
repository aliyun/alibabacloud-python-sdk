# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpsertContextModelResponseBody(DaraModel):
    def __init__(
        self,
        status: str = None,
    ):
        # The status of the call result. If the write operation is successful, success is returned. A single model can contain up to 50,000 elements, and a single request can include up to 2,000 elements. If either limit is exceeded, no elements are written in the current request.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('status') is not None:
            self.status = m.get('status')

        return self

