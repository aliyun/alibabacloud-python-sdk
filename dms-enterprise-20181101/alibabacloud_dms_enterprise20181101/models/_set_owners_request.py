# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetOwnersRequest(DaraModel):
    def __init__(
        self,
        owner_ids: str = None,
        owner_type: str = None,
        resource_id: str = None,
        tid: int = None,
    ):
        # The user IDs of the owners. Separate multiple user IDs with commas (,). You can call the [GetUser](https://help.aliyun.com/document_detail/147098.html) or [ListUsers](https://help.aliyun.com/document_detail/141938.html) operation to obtain the value of UserId.
        # > The parameter name for the user ID is UserId.
        # 
        # This parameter is required.
        self.owner_ids = owner_ids
        # The owner type. Valid values:
        # - INSTANCE: the owner of an instance.
        # - DATABASE: the owner of a physical database.
        # - LOGIC_DATABASE: the owner of a logical database.
        # - TABLE: the owner of a physical table.
        # - LOGIC_TABLE: the owner of a logical table.
        # 
        # This parameter is required.
        self.owner_type = owner_type
        # The resource ID. The resource ID varies based on the owner type. The mappings between owner types and resource IDs are as follows:
        # - INSTANCE: the InstanceId of the instance. You can call the [ListInstances](https://help.aliyun.com/document_detail/141936.html) operation to obtain the value of this parameter.
        # - DATABASE: the DatabaseId of the physical database. You can call the [ListDatabases](https://help.aliyun.com/document_detail/141873.html) operation to obtain the value of this parameter.
        # - LOGIC_DATABASE: the DatabaseId of the logical database. You can call the [ListLogicDatabases](https://help.aliyun.com/document_detail/141874.html) operation to obtain the value of this parameter.
        # - TABLE: the TableId of the physical table. You can call the [ListTables](https://help.aliyun.com/document_detail/141878.html) operation to obtain the value of this parameter.
        # - LOGIC_TABLE: the TableId of the logical table. You can call the [ListLogicTables](https://help.aliyun.com/document_detail/141875.html) operation to obtain the value of this parameter.
        # 
        # This parameter is required.
        self.resource_id = resource_id
        # The tenant ID.
        # > Move the pointer over the profile picture in the upper-right corner of the page to view the tenant ID. For more information, see [View tenant information](https://help.aliyun.com/document_detail/181330.html).
        self.tid = tid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.owner_ids is not None:
            result['OwnerIds'] = self.owner_ids

        if self.owner_type is not None:
            result['OwnerType'] = self.owner_type

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.tid is not None:
            result['Tid'] = self.tid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OwnerIds') is not None:
            self.owner_ids = m.get('OwnerIds')

        if m.get('OwnerType') is not None:
            self.owner_type = m.get('OwnerType')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('Tid') is not None:
            self.tid = m.get('Tid')

        return self

