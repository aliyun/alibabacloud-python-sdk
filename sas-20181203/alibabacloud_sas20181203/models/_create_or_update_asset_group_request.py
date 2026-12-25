# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateOrUpdateAssetGroupRequest(DaraModel):
    def __init__(
        self,
        group_id: int = None,
        group_name: str = None,
        resource_directory_account_id: int = None,
        uuids: str = None,
    ):
        # The ID of the server group for which you want to modify the server list.
        # > When you modify the relationship between an asset and an asset group, you must specify the ID of the asset group to be modified. You can call the [DescribeAllGroups](~~DescribeAllGroups~~) operation to obtain the ID. If you do not specify this parameter, this operation creates an asset group.
        self.group_id = group_id
        # The name of the server group for which you want to create or modify the server list.
        # > When you modify the relationship between a server and a server group, you must specify the name of the server group to be modified. You can invoke the [DescribeAllGroups](~~DescribeAllGroups~~) operation to obtain the name. If you do not specify the GroupId request parameter, this operation creates an asset group. In this case, you must specify this parameter.
        self.group_name = group_name
        # The ID of the member accounts in the resource folder (Alibaba Cloud accounts).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The UUIDs of the servers in the server group to be created or modified. Separate multiple UUIDs with commas (,).
        # 
        # > You can call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain the UUIDs of servers.
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

