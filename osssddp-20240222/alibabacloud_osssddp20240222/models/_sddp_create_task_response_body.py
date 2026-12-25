# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpCreateTaskResponseBody(DaraModel):
    def __init__(
        self,
        content: int = None,
        request_id: str = None,
    ):
        # The ID of the identification task returned after the task is created. If the task already exists, the existing task ID is returned.
        self.content = content
        # The unique identifier of the request. You can use the ID to query call records.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

