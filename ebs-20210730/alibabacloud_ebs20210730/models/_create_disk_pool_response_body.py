# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDiskPoolResponseBody(DaraModel):
    def __init__(
        self,
        disk_pool_id: str = None,
        order_id: int = None,
        request_id: str = None,
    ):
        # The ID of the disk pool instance.
        self.disk_pool_id = disk_pool_id
        # The order ID.
        self.order_id = order_id
        # The request ID. This parameter is returned regardless of whether the call is successful.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_pool_id is not None:
            result['DiskPoolId'] = self.disk_pool_id

        if self.order_id is not None:
            result['OrderId'] = self.order_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskPoolId') is not None:
            self.disk_pool_id = m.get('DiskPoolId')

        if m.get('OrderId') is not None:
            self.order_id = m.get('OrderId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

