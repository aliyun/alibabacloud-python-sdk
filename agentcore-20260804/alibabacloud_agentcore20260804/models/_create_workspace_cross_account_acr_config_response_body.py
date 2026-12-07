# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateWorkspaceCrossAccountAcrConfigResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.CreateWorkspaceCrossAccountAcrConfigResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business status code.
        # 
        # This parameter is required.
        self.code = code
        # The saved cross-account ACR configuration for the workspace.
        # 
        # This parameter is required.
        self.data = data
        # The HTTP status code.
        # 
        # This parameter is required.
        self.http_status_code = http_status_code
        # The response message.
        # 
        # This parameter is required.
        self.message = message
        # The request ID.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Indicates whether the request is successful.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.CreateWorkspaceCrossAccountAcrConfigResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class CreateWorkspaceCrossAccountAcrConfigResponseBodyData(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        instance_name: str = None,
        pull_role_arn: str = None,
        related_agent_count: int = None,
    ):
        # The ACR Enterprise instance ID of the account that owns the image. The instance must be in the same region as the current workspace.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The ACR instance name.
        # 
        # This parameter is required.
        self.instance_name = instance_name
        # The RAM pull role ARN of the account that owns the image. The role must trust agentcore.aliyuncs.com and have permissions to query the instance.
        # 
        # This parameter is required.
        self.pull_role_arn = pull_role_arn
        # The number of agents that use this instance and have at least one running version in the current workspace. The count is deduplicated by agentId and includes agents that pull images directly and agents that have caching enabled.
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

