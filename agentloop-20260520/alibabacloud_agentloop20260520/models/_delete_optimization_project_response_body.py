# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteOptimizationProjectResponseBody(DaraModel):
    def __init__(
        self,
        deleted: bool = None,
        request_id: str = None,
    ):
        # Indicates whether the deletion operation is completed.
        self.deleted = deleted
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.deleted is not None:
            result['deleted'] = self.deleted

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deleted') is not None:
            self.deleted = m.get('deleted')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

