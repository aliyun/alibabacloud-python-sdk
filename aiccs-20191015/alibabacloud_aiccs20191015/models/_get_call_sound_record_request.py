# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCallSoundRecordRequest(DaraModel):
    def __init__(
        self,
        call_id: str = None,
        create_time: str = None,
        owner_id: int = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The unique ID of the call.
        # 
        # 
        # You can call the [RobotCall](https://help.aliyun.com/document_detail/2717996.html) operation and view the **Data** response parameter to obtain this value.
        # 
        # This parameter is required.
        self.call_id = call_id
        # The call creation time. Format: YYYY-MM-DD hh:mm:ss.
        # 
        # 
        # You can call the [RobotCall](https://help.aliyun.com/document_detail/2717996.html) operation and view the **date** parameter in the **Response Header** to obtain this value.
        # 
        # This parameter is required.
        self.create_time = create_time
        self.owner_id = owner_id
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

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CallId') is not None:
            self.call_id = m.get('CallId')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

