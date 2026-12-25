# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreatePoolResponseBody(DaraModel):
    def __init__(
        self,
        order_id: str = None,
        pool_id: str = None,
        request_id: str = None,
    ):
        # The order ID in the Lingxiao sales domain. Production and deployment progress is subject to asynchronous processes. You can call GetPool to query the pool status.
        self.order_id = order_id
        # The ID of the created pool, in the g3p-xxxxxx format.
        self.pool_id = pool_id
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.order_id is not None:
            result['OrderId'] = self.order_id

        if self.pool_id is not None:
            result['PoolId'] = self.pool_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        if m.get('PoolId') is not None:
            self.pool_id = m.get('PoolId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

