# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyTagWithUuidRequest(DaraModel):
    def __init__(
        self,
        machine_types: str = None,
        resource_directory_account_id: int = None,
        tag_id: str = None,
        tag_list: str = None,
        target: str = None,
        uuid_list: str = None,
    ):
        # The type of the asset to be modified. Valid values:
        # - **ecs**: servers, including Alibaba Cloud and non-Alibaba Cloud servers.
        # - **cloud_product**: cloud services.
        # 
        # > If you do not specify this parameter, the default asset type is **ecs**.
        self.machine_types = machine_types
        # The ID of the member account (Alibaba Cloud account) in the resource folder.
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the tag to be modified.
        # 
        # > You can call the [DescribeGroupedTags](~~DescribeGroupedTags~~) operation to query the ID of the asset tag.
        self.tag_id = tag_id
        # The list of names of the tags to be modified. Separate multiple tag names with commas (,).
        # 
        # > You can call the [DescribeGroupedTags](~~DescribeGroupedTags~~) operation to query the list of names of the asset tags.
        # 
        # This parameter is required.
        self.tag_list = tag_list
        # The configuration information of the servers for host asset tag management. This parameter is in JSON format and includes the following fields:
        # 
        # - **Target**: the UUID of the server to be added or removed.
        # - **targetType**: the add mode for effective assets. Valid values:
        #     - **uuid**: Add by single server.
        #     - **groupId**: Add by server group.
        # - **flag**: the specific operation on the asset. Valid values:
        #     - **del**: Remove the server from the rule.
        #     - **add**: Add the server to the rule.
        self.target = target
        # The list of UUIDs of the asset instances under the tag to be modified. Separate multiple UUIDs with commas (,).
        # 
        # > You can call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to query the list of UUIDs of the asset instances under the asset tag. If this parameter is left empty, all asset instances under the tag specified by the **TagList** parameter are cleared.
        self.uuid_list = uuid_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.machine_types is not None:
            result['MachineTypes'] = self.machine_types

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.tag_id is not None:
            result['TagId'] = self.tag_id

        if self.tag_list is not None:
            result['TagList'] = self.tag_list

        if self.target is not None:
            result['Target'] = self.target

        if self.uuid_list is not None:
            result['UuidList'] = self.uuid_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MachineTypes') is not None:
            self.machine_types = m.get('MachineTypes')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TagId') is not None:
            self.tag_id = m.get('TagId')

        if m.get('TagList') is not None:
            self.tag_list = m.get('TagList')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('UuidList') is not None:
            self.uuid_list = m.get('UuidList')

        return self

