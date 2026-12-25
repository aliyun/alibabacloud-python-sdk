# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetTotalPublicUrlRequest(DaraModel):
    def __init__(
        self,
        call_id: str = None,
        call_time: str = None,
        check_subs: bool = None,
        owner_id: int = None,
        partner_key: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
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
        # > **CallTime** does not support parameters in the timestamp format.
        # 
        # This parameter is required.
        self.call_time = call_time
        # Specifies whether to verify the binding relationship. Valid values:
        # 
        # **true**: The binding relationship is verified.
        # 
        # **false**: The binding relationship is not verified.
        # 
        # This parameter is required.
        self.check_subs = check_subs
        self.owner_id = owner_id
        # The key of the number pool.
        # 
        # You can obtain the **number pool key** on the [Number Pool Management](https://dyplsnext.console.aliyun.com/number-pool) page in the Phone Number Privacy Protection console.
        # 
        # This parameter is required.
        self.partner_key = partner_key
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

        if self.check_subs is not None:
            result['CheckSubs'] = self.check_subs

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.partner_key is not None:
            result['PartnerKey'] = self.partner_key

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

        if m.get('CheckSubs') is not None:
            self.check_subs = m.get('CheckSubs')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PartnerKey') is not None:
            self.partner_key = m.get('PartnerKey')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

