# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryUserMinutesPermissionShrinkRequest(DaraModel):
    def __init__(
        self,
        tenant_context_shrink: str = None,
        staff_id: str = None,
        task_uuid: str = None,
    ):
        self.tenant_context_shrink = tenant_context_shrink
        # This parameter is required.
        self.staff_id = staff_id
        # This parameter is required.
        self.task_uuid = task_uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tenant_context_shrink is not None:
            result['TenantContext'] = self.tenant_context_shrink

        if self.staff_id is not None:
            result['staffId'] = self.staff_id

        if self.task_uuid is not None:
            result['taskUuid'] = self.task_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TenantContext') is not None:
            self.tenant_context_shrink = m.get('TenantContext')

        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')

        if m.get('taskUuid') is not None:
            self.task_uuid = m.get('taskUuid')

        return self

