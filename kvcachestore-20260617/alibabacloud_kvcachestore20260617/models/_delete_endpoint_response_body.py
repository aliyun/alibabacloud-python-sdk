# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteEndpointResponseBody(DaraModel):
    def __init__(
        self,
        pool_id: str = None,
        request_id: str = None,
        status: str = None,
    ):
        # Pool ID
        self.pool_id = pool_id
        # The request ID.
        self.request_id = request_id
        # The endpoint status after the request is accepted. The value is Deleting. For idempotent requests on deleted records, Deleted is returned.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

