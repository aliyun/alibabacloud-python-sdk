# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aliding20230426 import models as main_models
from darabonba.model import DaraModel

class QueryUserMinutesPermissionRequest(DaraModel):
    def __init__(
        self,
        tenant_context: main_models.QueryUserMinutesPermissionRequestTenantContext = None,
        staff_id: str = None,
        task_uuid: str = None,
    ):
        self.tenant_context = tenant_context
        # This parameter is required.
        self.staff_id = staff_id
        # This parameter is required.
        self.task_uuid = task_uuid

    def validate(self):
        if self.tenant_context:
            self.tenant_context.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tenant_context is not None:
            result['TenantContext'] = self.tenant_context.to_map()

        if self.staff_id is not None:
            result['staffId'] = self.staff_id

        if self.task_uuid is not None:
            result['taskUuid'] = self.task_uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TenantContext') is not None:
            temp_model = main_models.QueryUserMinutesPermissionRequestTenantContext()
            self.tenant_context = temp_model.from_map(m.get('TenantContext'))

        if m.get('staffId') is not None:
            self.staff_id = m.get('staffId')

        if m.get('taskUuid') is not None:
            self.task_uuid = m.get('taskUuid')

        return self

class QueryUserMinutesPermissionRequestTenantContext(DaraModel):
    def __init__(
        self,
        tenant_id: str = None,
    ):
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

