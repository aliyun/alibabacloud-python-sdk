# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryRecordFileDownloadUrlRequest(DaraModel):
    def __init__(
        self,
        call_id: str = None,
        call_time: str = None,
        owner_id: int = None,
        pool_key: str = None,
        product_type: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The call record ID, which is used to identify a call record.
        # 
        # You can obtain the call record ID by using one of the following methods:
        # - Query call records on the [Call Record Query](https://dyplsnext.console.aliyun.com/call) page in the console to obtain the **call record ID**.
        # - View the **call_id** field in the **Recording Status Report** receipt message.
        # 
        # This parameter is required.
        self.call_id = call_id
        # The call start time in the call record.
        # 
        # You can obtain the call start time by using one of the following methods:
        # 
        # - Query call records on the [Call Record Query](https://dyplsnext.console.aliyun.com/call) page in the console to obtain the **call start** time in the **Call Time** column.
        # - View the **call_time** field in the **Recording Status Report** receipt message.
        # 
        # > **CallTime** does not support parameters in the timestamp format.
        self.call_time = call_time
        self.owner_id = owner_id
        # The number pool key.
        # 
        # You can obtain the **number pool key** on the [Number Pool Management](https://dyplsnext.console.aliyun.com/number-pool) page in the Phone Number Privacy Protection console.
        # 
        # > Required when **ProductType** is empty.
        self.pool_key = pool_key
        # The product type. Valid values:
        # - **AXB_170**
        # - **AXN_170**
        # - **AXN_95**
        # - **AXN_EXTENSION_REUSE**
        # 
        # > - This parameter applies to former Alidayu customers and can be ignored by Alibaba Cloud users.
        # > - Required when **PoolKey** is empty.
        self.product_type = product_type
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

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

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pool_key is not None:
            result['PoolKey'] = self.pool_key

        if self.product_type is not None:
            result['ProductType'] = self.product_type

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('CallTime') is not None:
            self.call_time = m.get('CallTime')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PoolKey') is not None:
            self.pool_key = m.get('PoolKey')

        if m.get('ProductType') is not None:
            self.product_type = m.get('ProductType')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

