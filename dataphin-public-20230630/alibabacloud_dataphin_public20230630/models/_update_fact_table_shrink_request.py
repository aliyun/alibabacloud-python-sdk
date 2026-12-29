# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateFactTableShrinkRequest(DaraModel):
    def __init__(
        self,
        command_shrink: str = None,
        model_id: int = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The command passed as a JSON object. Specify at least one item to be modified. Unspecified fields retain their original values. The following example replaces all upstream dependencies. Example: {"Schedule":{"UpstreamNodes":[{"NodeId":"node_123"}]}}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command_shrink = command_shrink
        # Required. The model ID of the fact table. You can obtain this value from the CreateFactTable operation or the FACT row in the response of the ListLogicalTables operation.
        # 
        # This parameter is required.
        self.model_id = model_id
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, operations are performed in the production environment. In Standard mode, operations are performed in the development environment. You do not need to specify the Env parameter.
        # 
        # This parameter is required.
        self.project_id = project_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.command_shrink is not None:
            result['Command'] = self.command_shrink

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Command') is not None:
            self.command_shrink = m.get('Command')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

