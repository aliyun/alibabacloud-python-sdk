# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeContainerGroupedFieldDetailRequest(DaraModel):
    def __init__(
        self,
        criteria: str = None,
        group_field: str = None,
        resource_directory_account_id: int = None,
    ):
        # Specifies the conditions for searching assets. This parameter is in JSON format. Separate multiple conditions with commas (,). Example: `[{"name":"riskStatus","value":"YES"},{"name":"riskLevel","value":"2"}]`.
        # > You can search for assets by using conditions such as the instance ID, instance name, VPC ID, region, and public IP address. You can call the [DescribeCriteria](~~DescribeCriteria~~) operation to query the supported search conditions.
        # 
        # This parameter is required.
        self.criteria = criteria
        # The search field. Valid values:
        # - **pod**: Pod.
        # - **appName**: Application name.
        # - **clusterId**: Cluster ID.
        # - **namespace**: Namespace.
        # - **image**: Image.
        # - **containerScan**: Container scan.
        # 
        # This parameter is required.
        self.group_field = group_field
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.group_field is not None:
            result['GroupField'] = self.group_field

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('GroupField') is not None:
            self.group_field = m.get('GroupField')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

