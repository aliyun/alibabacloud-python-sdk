# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListVpcEndpointServiceUsersRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        region_id: str = None,
        service_id: str = None,
        user_arn: str = None,
        user_id: int = None,
        user_list_type: str = None,
    ):
        # The number of entries per page. Valid values: **1** to **1000**. Default value: **50**.
        self.max_results = max_results
        # The token for the next query. Valid values:
        # - If this is the first query or no next query is required, leave this parameter empty.
        # - If a next query is required, set this parameter to the **NextToken** value returned by the previous API call.
        self.next_token = next_token
        # The region ID of the endpoint service to query. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/120468.html) operation to obtain the region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the endpoint service.
        # 
        # This parameter is required.
        self.service_id = service_id
        # Retrieves the service whitelist by Alibaba Cloud account ARN. This parameter takes effect only when UserListType is set to UserARNs. If you do not specify this parameter, all service whitelist entries in the UserARN format are returned. Valid values:
        # - *
        # - acs:ram:*:<Alibaba Cloud account UID>:*
        # Note: If you enter an Alibaba Cloud account UID for UserARN, the system automatically converts it to the ARN format. For example, if you enter 1234567890, the system automatically converts it to acs:ram:*:1234567890:*.
        self.user_arn = user_arn
        # Retrieves the service whitelist by Alibaba Cloud account UID. This parameter takes effect only when UserListType is set to Users. If you do not specify this parameter, all service whitelist entries in the UID format are returned.
        self.user_id = user_id
        # The type of the service whitelist. We recommend that you use UserARNs. Valid values:
        # - Users: Filters by user ID and returns the Users list. This is the default value.
        # - UserARNs: Filters by user ARN and returns the UserARNs list.
        self.user_list_type = user_list_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.service_id is not None:
            result['ServiceId'] = self.service_id

        if self.user_arn is not None:
            result['UserARN'] = self.user_arn

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.user_list_type is not None:
            result['UserListType'] = self.user_list_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ServiceId') is not None:
            self.service_id = m.get('ServiceId')

        if m.get('UserARN') is not None:
            self.user_arn = m.get('UserARN')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserListType') is not None:
            self.user_list_type = m.get('UserListType')

        return self

