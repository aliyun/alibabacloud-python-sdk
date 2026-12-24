# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam20211201 import models as main_models
from darabonba.model import DaraModel

class ListCloudAccountRolesRequest(DaraModel):
    def __init__(
        self,
        cloud_account_id: str = None,
        cloud_account_role_health: str = None,
        cloud_account_role_name_starts_with: str = None,
        filter: List[main_models.ListCloudAccountRolesRequestFilter] = None,
        instance_id: str = None,
        max_results: int = None,
        next_token: str = None,
        status: str = None,
    ):
        # The cloud account ID.
        # 
        # This parameter is required.
        self.cloud_account_id = cloud_account_id
        # The health status of the cloud role. Valid values: healthy, unhealthy, and unknown. If omitted, this condition is not applied and is intersected with other conditions.
        self.cloud_account_role_health = cloud_account_role_health
        # The prefix of the cloud role name. Matches by name prefix. Wildcards are treated as literal characters. If omitted, this condition is not applied and is intersected with other conditions.
        self.cloud_account_role_name_starts_with = cloud_account_role_name_starts_with
        # The filter conditions.
        self.filter = filter
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The maximum number of entries to return per page.
        # 
        # - If you do not specify this parameter, the default value is 20.
        # 
        # - The maximum value is 100.
        self.max_results = max_results
        # The token that specifies the starting position of the next page.
        # 
        # - If you do not specify this parameter, the query starts from the first page by default.
        self.next_token = next_token
        # The status of the cloud role. Valid values: enabled and disabled. If omitted, this condition is not applied and is intersected with other conditions.
        self.status = status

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
        if self.cloud_account_id is not None:
            result['CloudAccountId'] = self.cloud_account_id

        if self.cloud_account_role_health is not None:
            result['CloudAccountRoleHealth'] = self.cloud_account_role_health

        if self.cloud_account_role_name_starts_with is not None:
            result['CloudAccountRoleNameStartsWith'] = self.cloud_account_role_name_starts_with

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

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccountId') is not None:
            self.cloud_account_id = m.get('CloudAccountId')

        if m.get('CloudAccountRoleHealth') is not None:
            self.cloud_account_role_health = m.get('CloudAccountRoleHealth')

        if m.get('CloudAccountRoleNameStartsWith') is not None:
            self.cloud_account_role_name_starts_with = m.get('CloudAccountRoleNameStartsWith')

        self.filter = []
        if m.get('Filter') is not None:
            for k1 in m.get('Filter'):
                temp_model = main_models.ListCloudAccountRolesRequestFilter()
                self.filter.append(temp_model.from_map(k1))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ListCloudAccountRolesRequestFilter(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: List[str] = None,
    ):
        # The name of the filter field. Valid values:
        # - CloudAccountRoleId: the cloud role ID.
        # - CloudAccountRoleName: the cloud role name.
        # - CloudAccountRoleExternalId: the business identifier of the cloud role.
        # - CloudAccountRoleUsageType: the usage type of the cloud role.
        self.name = name
        # The list of filter field values.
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

