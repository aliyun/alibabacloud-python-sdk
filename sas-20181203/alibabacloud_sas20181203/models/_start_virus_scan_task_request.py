# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StartVirusScanTaskRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        target_info: str = None,
    ):
        # The ID of the member accounts in the resource folder. The member accounts are Alibaba Cloud accounts.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The assets on which to execute the virus scan. You can select servers or server groups to scan for viruses. This parameter is represented as a character string format converted from a JSON array and contains the following fields:
        # - **type**: The Asset Type on which to execute the virus scan. Valid values:
        #     - **groupId**: server group.
        #     - **uuid**: server.    
        # - **name**: The name of the server or server group.
        # - **target**: The asset on which to execute the virus scan. Valid values:
        #     - If **type** is set to **groupId**, set this field to the ID of the server group. You can invoke the [DescribeAllGroups](~~DescribeAllGroups~~) operation to obtain the server group ID.
        #     - If **type** is set to **uuid**, set this field to the UUID of the server. You can invoke the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain the server UUID.
        # 
        # This parameter is required.
        self.target_info = target_info

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.target_info is not None:
            result['TargetInfo'] = self.target_info

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('TargetInfo') is not None:
            self.target_info = m.get('TargetInfo')

        return self

