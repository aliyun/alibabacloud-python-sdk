# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ComparePipelineVersionsShrinkRequest(DaraModel):
    def __init__(
        self,
        compare_command_shrink: str = None,
        context_shrink: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
    ):
        # Specifies the pipeline and version numbers to be compared. If only PipelineId is provided, the current draft and the online version are compared.
        # 
        # This parameter is required.
        self.compare_command_shrink = compare_command_shrink
        # The request context information.
        # 
        # This parameter is required.
        self.context_shrink = context_shrink
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.compare_command_shrink is not None:
            result['CompareCommand'] = self.compare_command_shrink

        if self.context_shrink is not None:
            result['Context'] = self.context_shrink

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CompareCommand') is not None:
            self.compare_command_shrink = m.get('CompareCommand')

        if m.get('Context') is not None:
            self.context_shrink = m.get('Context')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        return self

