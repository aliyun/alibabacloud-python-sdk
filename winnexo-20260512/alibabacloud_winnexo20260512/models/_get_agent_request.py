# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAgentRequest(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        app_token: str = None,
        graph_name: str = None,
        operating_object_name: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # The ID of the digital worker, represented as a decimal string. This parameter is mutually exclusive with operatingObjectName.
        self.agent_id = agent_id
        # The platform application token issued by the console. When using an application proxy identity, specify the delegated user by opsUserId or opsUserCode based on the application configuration.
        self.app_token = app_token
        # The technical name of the graph used to distinguish historical workers with the same name. This parameter can be passed only when querying by operatingObjectName.
        self.graph_name = graph_name
        # The technical name of the digital worker. This parameter is mutually exclusive with agentId. When querying historical workers with the same name, you can use this parameter together with graphName for precise positioning.
        self.operating_object_name = operating_object_name
        # The user code of the delegated user within the tenant. This parameter is used only when the proxy identity type of the application is source_uid.
        self.ops_user_code = ops_user_code
        # The WinNexo user ID of the delegated user. This parameter is used only when the proxy identity type of the application is winnexo_uid.
        self.ops_user_id = ops_user_id
        # The ID of the target tenant. If omitted, the default tenant of the caller is used. The caller must have access permissions for the tenant.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.graph_name is not None:
            result['graphName'] = self.graph_name

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('graphName') is not None:
            self.graph_name = m.get('graphName')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

