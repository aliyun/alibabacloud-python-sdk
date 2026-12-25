# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OperateAxgGroupRequest(DaraModel):
    def __init__(
        self,
        group_id: int = None,
        numbers: str = None,
        operate_type: str = None,
        owner_id: int = None,
        pool_key: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
    ):
        # The ID of the G group in AXG, which is the GID.
        # 
        # You can view the GID by using one of the following methods:
        # - To view the GID, log on to the Phone Number Privacy Protection console, go to the [Number Pool Management](https://dyplsnext.console.aliyun.com/number-pool) page, filter for **AXG Private Number**, and then click **G Number Group Management** to view the GIDs of all G number groups.
        # - If the G number group was created by calling the [CreateAxgGroup](https://help.aliyun.com/document_detail/110250.html) operation, the **GroupID** response parameter of the operation is the **GroupID** request parameter here.
        # 
        # > A G number group must contain at least one phone number.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The phone numbers to be operated on.
        # 
        # Separate multiple phone numbers with commas (,). You can specify up to 200 phone numbers at a time.
        # 
        # > - If you set the **OperateType** parameter to **addNumbers**, the phone numbers specified by the **Numbers** parameter are **added** to the G number group.
        # > - If you set the **OperateType** parameter to **deleteNumbers**, the phone numbers specified by the **Numbers** parameter are **deleted** from the G number group.
        # > - If you set the **OperateType** parameter to **overwriteNumbers**, the existing phone numbers in the G number group are **fully replaced** with the phone numbers specified by the **Numbers** parameter.
        # 
        # This parameter is required.
        self.numbers = numbers
        # The type of operation to perform on the G number group. Valid values:
        # - **addNumbers**: adds phone numbers.
        # - **deleteNumbers**: deletes phone numbers.
        # - **overwriteNumbers**: fully replaces phone numbers. All existing phone numbers in the G number group are deleted and new phone numbers are added.
        # 
        # > - You can add up to 200 phone numbers at a time.
        # > - When you fully replace phone numbers, the G number group can contain a maximum of 200 existing phone numbers.
        # 
        # This parameter is required.
        self.operate_type = operate_type
        self.owner_id = owner_id
        # The key of the number pool.
        # 
        # You can obtain the **number pool key** on the [Number Pool Management](https://dyplsnext.console.aliyun.com/number-pool) page in the Phone Number Privacy Protection console.
        # 
        # This parameter is required.
        self.pool_key = pool_key
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.numbers is not None:
            result['Numbers'] = self.numbers

        if self.operate_type is not None:
            result['OperateType'] = self.operate_type

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pool_key is not None:
            result['PoolKey'] = self.pool_key

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('Numbers') is not None:
            self.numbers = m.get('Numbers')

        if m.get('OperateType') is not None:
            self.operate_type = m.get('OperateType')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PoolKey') is not None:
            self.pool_key = m.get('PoolKey')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        return self

