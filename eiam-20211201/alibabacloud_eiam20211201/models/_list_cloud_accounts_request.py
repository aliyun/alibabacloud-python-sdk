# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam20211201 import models as main_models
from darabonba.model import DaraModel

class ListCloudAccountsRequest(DaraModel):
    def __init__(
        self,
        cloud_account_health: str = None,
        cloud_account_name_starts_with: str = None,
        filter: List[main_models.ListCloudAccountsRequestFilter] = None,
        instance_id: str = None,
        max_results: int = None,
        next_token: str = None,
        privilege_status: str = None,
    ):
        # The health status of the cloud account. Valid values: healthy, unhealthy, and unknown. If omitted, this condition is not applied and is intersected with other conditions.
        self.cloud_account_health = cloud_account_health
        # The prefix of the cloud account name. Matches by name prefix. Wildcards are treated as literal characters. If omitted, this condition is not applied and is intersected with other conditions.
        self.cloud_account_name_starts_with = cloud_account_name_starts_with
        # The filter conditions.
        self.filter = filter
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The maximum number of entries per page.
        # - If this parameter is not specified, the default value is 20.
        # - The maximum value is 100.
        self.max_results = max_results
        # The token that specifies the starting position of the next page.
        # - If this parameter is not specified, the query starts from the first page by default.
        self.next_token = next_token
        # The privilege status. Valid values: enabled and disabled. If omitted, this condition is not applied and is intersected with other conditions.
        self.privilege_status = privilege_status

    def validate(self):
        if self.filter:
            for v1 in self.filter:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_account_health is not None:
            result['CloudAccountHealth'] = self.cloud_account_health

        if self.cloud_account_name_starts_with is not None:
            result['CloudAccountNameStartsWith'] = self.cloud_account_name_starts_with

        result['Filter'] = []
        if self.filter is not None:
            for k1 in self.filter:
                result['Filter'].append(k1.to_map() if k1 else None)

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.privilege_status is not None:
            result['PrivilegeStatus'] = self.privilege_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccountHealth') is not None:
            self.cloud_account_health = m.get('CloudAccountHealth')

        if m.get('CloudAccountNameStartsWith') is not None:
            self.cloud_account_name_starts_with = m.get('CloudAccountNameStartsWith')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.ListCloudAccountsRequestFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('PrivilegeStatus') is not None:
            self.privilege_status = m.get('PrivilegeStatus')

        return self

class ListCloudAccountsRequestFilter(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: List[str] = None,
    ):
        # The name of the filter field. Valid values:
        # - CloudAccountId: the ID of the cloud account.
        # - CloudAccountExternalId: the external unique identifier of the cloud account.
        # - CloudAccountVendorType: the type of the cloud account.
        self.name = name
        # The list of values for the filter field.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

