# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListWorkspaceCrossAccountAcrConfigAgentsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        current_pull_role_arn: str = None,
        http_status_code: int = None,
        impact_token: str = None,
        items: List[main_models.ListWorkspaceCrossAccountAcrConfigAgentsResponseBodyItems] = None,
        max_results: int = None,
        message: str = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The business status code.
        # 
        # This parameter is required.
        self.code = code
        # The current pull role from the same snapshot as the confirmation credential.
        # 
        # This parameter is required.
        self.current_pull_role_arn = current_pull_role_arn
        # The HTTP status code.
        # 
        # This parameter is required.
        self.http_status_code = http_status_code
        # The impact confirmation credential issued by the server. It is bound to the tenant, workspace, instance, current role revision, and the complete set of associated agent IDs. It is also issued for an empty list.
        # 
        # This parameter is required.
        self.impact_token = impact_token
        # The associated agents on the current page.
        # 
        # This parameter is required.
        self.items = items
        # Returns the default page size of 20 when maxResults is omitted or set to 0 in the request.
        # 
        # This parameter is required.
        self.max_results = max_results
        # The response message.
        # 
        # This parameter is required.
        self.message = message
        # The cursor for the next page. Empty for the last page.
        self.next_token = next_token
        # The request ID.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful.
        # 
        # This parameter is required.
        self.success = success
        # The total number of deduplicated agents in the current snapshot.
        # 
        # This parameter is required.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.current_pull_role_arn is not None:
            result['currentPullRoleArn'] = self.current_pull_role_arn

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.impact_token is not None:
            result['impactToken'] = self.impact_token

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.message is not None:
            result['message'] = self.message

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('currentPullRoleArn') is not None:
            self.current_pull_role_arn = m.get('currentPullRoleArn')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('impactToken') is not None:
            self.impact_token = m.get('impactToken')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListWorkspaceCrossAccountAcrConfigAgentsResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListWorkspaceCrossAccountAcrConfigAgentsResponseBodyItems(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        agent_name: str = None,
    ):
        # The stable identifier of the associated agent.
        # 
        # This parameter is required.
        self.agent_id = agent_id
        # The display name of the associated agent.
        # 
        # This parameter is required.
        self.agent_name = agent_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.agent_name is not None:
            result['agentName'] = self.agent_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('agentName') is not None:
            self.agent_name = m.get('agentName')

        return self

