# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateDerivedAtomicIndexShrinkRequest(DaraModel):
    def __init__(
        self,
        atomic_index_id: int = None,
        command_shrink: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # Required. The ID of the derived atomic metric returned by CreateDerivedAtomicIndex.
        # 
        # This parameter is required.
        self.atomic_index_id = atomic_index_id
        # Required. Pass a JSON object. Specify at least one field to modify. Unspecified fields retain their original values. Example: {"Expression":"pay_amount / pay_order_count"}. Replace the IDs, names, and expressions in the example with actual values.
        # 
        # This parameter is required.
        self.command_shrink = command_shrink
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator.
        self.op_user_id = op_user_id
        # Required. The positive integer ID of the target project. In Basic mode, operations are performed in the production environment. In Standard mode, operations are performed in the development environment. You do not need to pass the Env parameter.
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
        if self.atomic_index_id is not None:
            result['AtomicIndexId'] = self.atomic_index_id

        if self.command_shrink is not None:
            result['Command'] = self.command_shrink

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AtomicIndexId') is not None:
            self.atomic_index_id = m.get('AtomicIndexId')

        if m.get('Command') is not None:
            self.command_shrink = m.get('Command')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

