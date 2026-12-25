# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAtomicIndexVersionRequest(DaraModel):
    def __init__(
        self,
        env: str = None,
        id: int = None,
        model_version: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
    ):
        # For dual-environment projects, set this parameter to DEV to query the development environment or PROD to query the production environment. For basic projects, only PROD is supported. If this parameter is omitted, the default value is PROD.
        self.env = env
        # Required. The value can be obtained from Data.Data[].Id returned by ListAtomicIndex, or from Data[].ModelId returned by GetObjectVersions. Do not pass the Id of the version record.
        # 
        # This parameter is required.
        self.id = id
        # Required. Call GetObjectVersions first, select Data[].Version for the same object and environment, and pass the value as a string exactly as returned. Do not pass the Id of the version record.
        # 
        # This parameter is required.
        self.model_version = model_version
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The ID of the operator user.
        self.op_user_id = op_user_id
        # Required. Specify the ID of the project to which the target object belongs. The project and environment must be consistent with those used when the object was obtained.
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
        if self.env is not None:
            result['Env'] = self.env

        if self.id is not None:
            result['Id'] = self.id

        if self.model_version is not None:
            result['ModelVersion'] = self.model_version

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ModelVersion') is not None:
            self.model_version = m.get('ModelVersion')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        return self

