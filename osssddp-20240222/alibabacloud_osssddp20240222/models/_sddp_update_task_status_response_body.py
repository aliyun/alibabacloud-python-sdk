# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpUpdateTaskStatusResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        updated: bool = None,
    ):
        # The unique identifier of the request. You can use the ID to query call records.
        self.request_id = request_id
        # Indicates whether the task status has been updated. A value of true indicates that the request was successfully processed.
        self.updated = updated

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.updated is not None:
            result['Updated'] = self.updated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Updated') is not None:
            self.updated = m.get('Updated')

        return self

