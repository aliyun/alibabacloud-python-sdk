# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdatePipelineIncrementallyByAsyncShrinkRequest(DaraModel):
    def __init__(
        self,
        context_shrink: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        update_command_shrink: str = None,
    ):
        # The request context information.
        # 
        # This parameter is required.
        self.context_shrink = context_shrink
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the user who performs the operation.
        self.op_user_id = op_user_id
        # Specifies the existing task and the content to be updated. Provide at least one actual change. Configurations that are not passed retain their original values.
        # 
        # This parameter is required.
        self.update_command_shrink = update_command_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_shrink is not None:
            result['Context'] = self.context_shrink

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.update_command_shrink is not None:
            result['UpdateCommand'] = self.update_command_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Context') is not None:
            self.context_shrink = m.get('Context')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('UpdateCommand') is not None:
            self.update_command_shrink = m.get('UpdateCommand')

        return self

