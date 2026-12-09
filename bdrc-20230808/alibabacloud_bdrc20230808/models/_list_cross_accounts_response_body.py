# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_bdrc20230808 import models as main_models
from darabonba.model import DaraModel

class ListCrossAccountsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListCrossAccountsResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListCrossAccountsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListCrossAccountsResponseBodyData(DaraModel):
    def __init__(
        self,
        content: List[main_models.ListCrossAccountsResponseBodyDataContent] = None,
        max_results: int = None,
        next_token: str = None,
        total_count: int = None,
    ):
        # The response content.
        self.content = content
        # The maximum number of results requested.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The total number of results.
        self.total_count = total_count

    def validate(self):
        if self.content:
            for v1 in self.content:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Content'] = []
        if self.content is not None:
            for k1 in self.content:
                result['Content'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.content = []
        if m.get('Content') is not None:
            for k1 in m.get('Content'):
                temp_model = main_models.ListCrossAccountsResponseBodyDataContent()
                self.content.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListCrossAccountsResponseBodyDataContent(DaraModel):
    def __init__(
        self,
        created_time: int = None,
        management_mode: str = None,
        parent_target_id: str = None,
        target_id: str = None,
        target_type: str = None,
    ):
        # The creation time. The value is a UNIX timestamp in seconds.
        self.created_time = created_time
        # The management mode.
        self.management_mode = management_mode
        # The ID of the parent target that triggers the automatic management of the current target. This parameter takes effect only when ManagementMode is set to AUTO.
        self.parent_target_id = parent_target_id
        # The ID of the cross-account management target.
        self.target_id = target_id
        # The type of the cross-account management target.
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.management_mode is not None:
            result['ManagementMode'] = self.management_mode

        if self.parent_target_id is not None:
            result['ParentTargetId'] = self.parent_target_id

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('ManagementMode') is not None:
            self.management_mode = m.get('ManagementMode')

        if m.get('ParentTargetId') is not None:
            self.parent_target_id = m.get('ParentTargetId')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

