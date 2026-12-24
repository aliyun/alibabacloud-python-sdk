# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetFileStorageCredentialWithEnvRequest(DaraModel):
    def __init__(
        self,
        env: str = None,
        op_tenant_id: int = None,
        op_user_id: str = None,
        project_id: int = None,
        purpose: str = None,
        use_vpc_endpoint: bool = None,
    ):
        # The environment identifier. Valid values: DEV and PROD. If this parameter is not specified, the default environment logic of the project is used.
        self.env = env
        # The tenant ID.
        # 
        # This parameter is required.
        self.op_tenant_id = op_tenant_id
        # The operator user ID.
        self.op_user_id = op_user_id
        # The project ID. This parameter is required when the temporary authorization is used to create a resource file.
        self.project_id = project_id
        # The purpose of the authorization. Valid values: RESOURCE (used to create a resource file), COMPUTE_SOURCE_SETTING (used to store compute source configurations), and NONE (no specific purpose). Default value: NONE.
        self.purpose = purpose
        # Specifies whether to use the internal endpoint. Default value: false.
        self.use_vpc_endpoint = use_vpc_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.env is not None:
            result['Env'] = self.env

        if self.op_tenant_id is not None:
            result['OpTenantId'] = self.op_tenant_id

        if self.op_user_id is not None:
            result['OpUserId'] = self.op_user_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.purpose is not None:
            result['Purpose'] = self.purpose

        if self.use_vpc_endpoint is not None:
            result['UseVpcEndpoint'] = self.use_vpc_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Env') is not None:
            self.env = m.get('Env')

        if m.get('OpTenantId') is not None:
            self.op_tenant_id = m.get('OpTenantId')

        if m.get('OpUserId') is not None:
            self.op_user_id = m.get('OpUserId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('Purpose') is not None:
            self.purpose = m.get('Purpose')

        if m.get('UseVpcEndpoint') is not None:
            self.use_vpc_endpoint = m.get('UseVpcEndpoint')

        return self

