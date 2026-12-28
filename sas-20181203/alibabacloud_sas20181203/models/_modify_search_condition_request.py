# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifySearchConditionRequest(DaraModel):
    def __init__(
        self,
        filter_conditions: str = None,
        name: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        type: str = None,
    ):
        # The filter conditions. This parameter is in JSON format. Pay attention to the case sensitivity when you specify this parameter. This parameter contains the following fields:
        # 
        # - **filterParams**: the filter parameters. This parameter is in JSON format and contains the following fields:
        #   - **label**: the display name for search in the console.
        #   - **value**: the filter parameter conditions. This parameter is in JSON format and contains the following fields:
        # 
        #      - **name**: the field of the filter condition. For more information about the valid values of this field, see the description.
        #      - **value**: the value of the filter condition field.
        # 
        # - **LogicalExp**: the logical relationship between multiple filter conditions. Valid values:
        #   - **OR**: OR
        #   - **AND**: AND
        # > Valid values of **name**:
        # > - If **Type** is set to **ecs**, you can call the [DescribeCriteria](~~DescribeCriteria~~) operation to query the supported search conditions.
        # > - If **Type** is set to **cloud_product**, you can call the [GetCloudAssetCriteria](~~GetCloudAssetCriteria~~) operation to query the supported search conditions.
        self.filter_conditions = filter_conditions
        # The name of the common filter condition.
        # 
        # This parameter is required.
        self.name = name
        # The ID of the member accounts in the resource folder. The member accounts are Alibaba Cloud accounts.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address of the request. You do not need to specify this parameter because the system automatically obtains it.
        self.source_ip = source_ip
        # The asset type. Default value: **ecs**. Valid values:
        # - **ecs**: server assets
        # - **cloud_product**: cloud services
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filter_conditions is not None:
            result['FilterConditions'] = self.filter_conditions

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
        if m.get('FilterConditions') is not None:
            self.filter_conditions = m.get('FilterConditions')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

