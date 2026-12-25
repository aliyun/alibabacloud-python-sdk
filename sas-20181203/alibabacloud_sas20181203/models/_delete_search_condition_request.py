# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSearchConditionRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        type: str = None,
    ):
        # The name of the frequently used filter condition.
        # > Call the [DescribeSearchCondition](~~DescribeSearchCondition~~) operation to obtain the value.
        # 
        # This parameter is required.
        self.name = name
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address.
        self.source_ip = source_ip
        # The asset type. Default value: ecs. Valid values:
        # 
        # -  **ecs**: host asset
        # -  **cloud_product**: cloud service
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

