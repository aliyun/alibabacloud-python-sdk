# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TagResourcesResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        data: str = None,
    ):
        # The request ID. You can use this ID to query request logs and troubleshoot issues.
        self.request_id = request_id
        # The response data returned after the tag processing flow completes.
        self.data = data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.data is not None:
            result['data'] = self.data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('data') is not None:
            self.data = m.get('data')

        return self

