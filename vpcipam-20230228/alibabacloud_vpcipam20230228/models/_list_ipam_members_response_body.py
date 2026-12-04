# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpcipam20230228 import models as main_models
from darabonba.model import DaraModel

class ListIpamMembersResponseBody(DaraModel):
    def __init__(
        self,
        count: int = None,
        max_results: int = None,
        member_infos: List[main_models.ListIpamMembersResponseBodyMemberInfos] = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The number of entries returned in the paginated query.
        self.count = count
        # The maximum number of entries to return for a paginated query. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The information about the members managed by the IPAM trusted service.
        self.member_infos = member_infos
        # The token for the next query. Valid values:
        # - If **NextToken** is empty, no subsequent query is available.
        # - If **NextToken** returns a value, the value is the token used to start the next query.
        self.next_token = next_token
        # The ID of the request.
        self.request_id = request_id
        # The total number of entries queried.
        self.total_count = total_count

    def validate(self):
        if self.member_infos:
            for v1 in self.member_infos:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        result['MemberInfos'] = []
        if self.member_infos is not None:
            for k1 in self.member_infos:
                result['MemberInfos'].append(k1.to_map() if k1 else None)

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        self.member_infos = []
        if m.get('MemberInfos') is not None:
            for k1 in m.get('MemberInfos'):
                temp_model = main_models.ListIpamMembersResponseBodyMemberInfos()
                self.member_infos.append(temp_model.from_map(k1))

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListIpamMembersResponseBodyMemberInfos(DaraModel):
    def __init__(
        self,
        creation_time: str = None,
        member_id: str = None,
        member_type: str = None,
        status: str = None,
    ):
        # The time when the member was added. The time is in the ISO 8601 format and the UTC time zone.
        self.creation_time = creation_time
        # The ID of the member.
        # 
        # - **Folder ID**: the ID of the folder.
        # 
        # - **Account UID**: the UID of member accounts in the resource directory.
        self.member_id = member_id
        # The type of the member. Valid values:
        # 
        # - **Folder**: folder.
        # 
        # - **Account**: member accounts in the resource directory.
        self.member_type = member_type
        # The status of the member managed by the IPAM trusted service. Valid values:
        # 
        # - **Created**: The member is managed.
        # - **Deleted**: The member is removed.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.member_id is not None:
            result['MemberId'] = self.member_id

        if self.member_type is not None:
            result['MemberType'] = self.member_type

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('MemberId') is not None:
            self.member_id = m.get('MemberId')

        if m.get('MemberType') is not None:
            self.member_type = m.get('MemberType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

