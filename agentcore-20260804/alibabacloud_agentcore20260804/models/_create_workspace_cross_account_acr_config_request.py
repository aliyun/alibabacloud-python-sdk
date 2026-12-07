# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateWorkspaceCrossAccountAcrConfigRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateWorkspaceCrossAccountAcrConfigRequestBody = None,
    ):
        # Specifies the ACR Enterprise instance ID and RAM pull role ARN of the account that owns the image for shared use in the current workspace.
        # 
        # This parameter is required.
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.CreateWorkspaceCrossAccountAcrConfigRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class CreateWorkspaceCrossAccountAcrConfigRequestBody(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        pull_role_arn: str = None,
    ):
        # The ACR Enterprise instance ID of the account that owns the image. The instance must be in the same region as the current workspace.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The RAM pull role ARN of the account that owns the image. The role must trust agentcore.aliyuncs.com and have permissions to query the instance.
        # 
        # This parameter is required.
        self.pull_role_arn = pull_role_arn

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.pull_role_arn is not None:
            result['pullRoleArn'] = self.pull_role_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('pullRoleArn') is not None:
            self.pull_role_arn = m.get('pullRoleArn')

        return self

