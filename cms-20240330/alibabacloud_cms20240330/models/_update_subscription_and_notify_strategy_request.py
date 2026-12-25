# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateSubscriptionAndNotifyStrategyRequest(DaraModel):
    def __init__(
        self,
        body: main_models.SubscriptionAndNotifyStrategyForModify = None,
        workspace: str = None,
    ):
        # The update content of the subscription and notification policy. The uuid field specifies the target policy, and the version field is used to verify the policy version. You can specify the basic information, subscription configuration, or notification configuration to be modified.
        self.body = body
        # The identifier of the workspace to which the subscription and notification policy to be updated belongs.
        # 
        # This parameter is required.
        self.workspace = workspace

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

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.SubscriptionAndNotifyStrategyForModify()
            self.body = temp_model.from_map(m.get('body'))

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

