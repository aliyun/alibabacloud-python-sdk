# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataphin_public20230630 import models as main_models
from darabonba.model import DaraModel

class HandleApprovalTaskRequest(DaraModel):
    def __init__(
        self,
        handle_command: main_models.HandleApprovalTaskRequestHandleCommand = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
    ):
        # The approval task processing request.
        # 
        # This parameter is required.
        self.handle_command = handle_command
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id

    def validate(self):
        if self.handle_command:
            self.handle_command.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.handle_command is not None:
            result['HandleCommand'] = self.handle_command.to_map()

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HandleCommand') is not None:
            temp_model = main_models.HandleApprovalTaskRequestHandleCommand()
            self.handle_command = temp_model.from_map(m.get('HandleCommand'))

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        return self

class HandleApprovalTaskRequestHandleCommand(DaraModel):
    def __init__(
        self,
        comment: str = None,
        flow_id: int = None,
        operation: str = None,
    ):
        # The approval comment.
        # 
        # This parameter is required.
        self.comment = comment
        # The ID of the approval flow. This value must be the same as the FlowId returned by GetApprovalTaskDetail.
        # 
        # This parameter is required.
        self.flow_id = flow_id
        # The processing operation. Valid values: APPROVE and REJECT.
        # 
        # This parameter is required.
        self.operation = operation

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.comment is not None:
            result['Comment'] = self.comment

        if self.flow_id is not None:
            result['FlowId'] = self.flow_id

        if self.operation is not None:
            result['Operation'] = self.operation

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Comment') is not None:
            self.comment = m.get('Comment')

        if m.get('FlowId') is not None:
            self.flow_id = m.get('FlowId')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        return self

