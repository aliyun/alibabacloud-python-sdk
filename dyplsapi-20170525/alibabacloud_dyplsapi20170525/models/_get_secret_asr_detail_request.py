# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetSecretAsrDetailRequest(DaraModel):
    def __init__(
        self,
        call_id: str = None,
        call_time: str = None,
        pool_key: str = None,
    ):
        # The ID of the call record, which is used to identify a call record.
        # 
        # You can obtain the ID by using one of the following methods:
        # - Go to the [Call Record Query](https://dyplsnext.console.aliyun.com/call) page in the console to query and obtain the **call record ID**.
        # - View the **call_id** field in the **recording status report** receipt message.
        # 
        # This parameter is required.
        self.call_id = call_id
        # The time when the call was initiated in the call record.
        # 
        # You can obtain the time by using one of the following methods:
        # 
        # - Go to the [Call Record Query](https://dyplsnext.console.aliyun.com/call) page in the console to query and obtain the **call initiation** time in the **Call Time** column.
        # - View the **call_time** field in the **recording status report** receipt message.
        # 
        # > The **CallTime** parameter does not support timestamps.
        # 
        # This parameter is required.
        self.call_time = call_time
        # The key of the number pool.
        # 
        # You can obtain the key on the [Number Pool Management](https://dyplsnext.console.aliyun.com/number-pool) page in the Phone Number Privacy Protection console.
        # 
        # This parameter is required.
        self.pool_key = pool_key

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.call_id is not None:
            result['CallId'] = self.call_id

        if self.call_time is not None:
            result['CallTime'] = self.call_time

        if self.pool_key is not None:
            result['PoolKey'] = self.pool_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('CallTime') is not None:
            self.call_time = m.get('CallTime')

        if m.get('PoolKey') is not None:
            self.pool_key = m.get('PoolKey')

        return self

