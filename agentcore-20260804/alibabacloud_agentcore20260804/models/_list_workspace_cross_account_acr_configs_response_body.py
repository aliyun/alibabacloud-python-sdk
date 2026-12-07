# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class ListWorkspaceCrossAccountAcrConfigsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        items: List[main_models.ListWorkspaceCrossAccountAcrConfigsResponseBodyItems] = None,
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
        # The HTTP status code.
        # 
        # This parameter is required.
        self.http_status_code = http_status_code
        # The instance configurations on the current page.
        # 
        # This parameter is required.
        self.items = items
        # The actual number of items per page. If maxResults is omitted or set to 0 in the request, the default page size of 20 is returned.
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
        # The total number of configurations matched under the current query conditions.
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

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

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

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.ListWorkspaceCrossAccountAcrConfigsResponseBodyItems()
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

class ListWorkspaceCrossAccountAcrConfigsResponseBodyItems(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        instance_name: str = None,
        pull_role_arn: str = None,
        related_agent_count: int = None,
    ):
        # The ACR Enterprise instance ID of the account to which the image belongs. The instance is in the same region as the current workspace.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The ACR instance name.
        # 
        # This parameter is required.
        self.instance_name = instance_name
        # The RAM pull role ARN of the account to which the image belongs. The role trusts agentcore.aliyuncs.com and can query the instance.
        # 
        # This parameter is required.
        self.pull_role_arn = pull_role_arn
        # The number of agents that use this instance in at least one running version within the current workspace. The count is deduplicated by agentId and includes agents with direct pull and cache enabled.
        # 
        # This parameter is required.
        self.related_agent_count = related_agent_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.instance_name is not None:
            result['instanceName'] = self.instance_name

        if self.pull_role_arn is not None:
            result['pullRoleArn'] = self.pull_role_arn

        if self.related_agent_count is not None:
            result['relatedAgentCount'] = self.related_agent_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('instanceName') is not None:
            self.instance_name = m.get('instanceName')

        if m.get('pullRoleArn') is not None:
            self.pull_role_arn = m.get('pullRoleArn')

        if m.get('relatedAgentCount') is not None:
            self.related_agent_count = m.get('relatedAgentCount')

        return self

