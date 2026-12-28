# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class DescribeSecurityGroupForIntranetSyntheticResponseBody(DaraModel):
    def __init__(
        self,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        security_groups: List[main_models.DescribeSecurityGroupForIntranetSyntheticResponseBodySecurityGroups] = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The message returned by the API operation.
        self.message = message
        # The page number of the returned results. The page number for aggregated results is 1.
        self.page_number = page_number
        # The number of entries per page for paginated responses. The number of security groups returned in the current response for aggregated responses.
        self.page_size = page_size
        # Id of the request
        self.request_id = request_id
        # The list of unmanaged security groups that meet the query conditions. Each item includes the security group ID and name.
        self.security_groups = security_groups
        # The result status returned by the API operation. A value of `true` indicates success, and a value of `false` indicates failure.
        self.success = success
        # The total number of security groups in the ECS query results for paginated responses. The total number of security groups returned in the current response for aggregated responses.
        self.total_count = total_count

    def validate(self):
        if self.security_groups:
            for v1 in self.security_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.message is not None:
            result['message'] = self.message

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['securityGroups'] = []
        if self.security_groups is not None:
            for k1 in self.security_groups:
                result['securityGroups'].append(k1.to_map() if k1 else None)

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.security_groups = []
        if m.get('securityGroups') is not None:
            for k1 in m.get('securityGroups'):
                temp_model = main_models.DescribeSecurityGroupForIntranetSyntheticResponseBodySecurityGroups()
                self.security_groups.append(temp_model.from_map(k1))

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class DescribeSecurityGroupForIntranetSyntheticResponseBodySecurityGroups(DaraModel):
    def __init__(
        self,
        security_group_id: str = None,
        security_group_name: str = None,
    ):
        # The ID of the security group.
        self.security_group_id = security_group_id
        # The name of the security group.
        self.security_group_name = security_group_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.security_group_id is not None:
            result['securityGroupId'] = self.security_group_id

        if self.security_group_name is not None:
            result['securityGroupName'] = self.security_group_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('securityGroupId') is not None:
            self.security_group_id = m.get('securityGroupId')

        if m.get('securityGroupName') is not None:
            self.security_group_name = m.get('securityGroupName')

        return self

