# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateWorkspaceCrossAccountAcrConfigRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateWorkspaceCrossAccountAcrConfigRequestBody = None,
    ):
        # Specifies the new RAM pull role ARN and the impactToken obtained when the user confirms the list of associated agents. This credential is required even if the list is empty.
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
            temp_model = main_models.UpdateWorkspaceCrossAccountAcrConfigRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UpdateWorkspaceCrossAccountAcrConfigRequestBody(DaraModel):
    def __init__(
        self,
        impact_token: str = None,
        pull_role_arn: str = None,
    ):
        # The original credential obtained from the associated agent list upon user confirmation. This parameter is required even if the number of associated agents is zero.
        # 
        # This parameter is required.
        self.impact_token = impact_token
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
        if self.impact_token is not None:
            result['impactToken'] = self.impact_token

        if self.pull_role_arn is not None:
            result['pullRoleArn'] = self.pull_role_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('impactToken') is not None:
            self.impact_token = m.get('impactToken')

        if m.get('pullRoleArn') is not None:
            self.pull_role_arn = m.get('pullRoleArn')

        return self

