# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCollaborationGroupAgentsShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_names_shrink: str = None,
        app_token: str = None,
        collaboration_group_id: str = None,
        expected_version: int = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # The technical names of the digital employees. Submit 1 to 10 items.
        # 
        # This parameter is required.
        self.agent_names_shrink = agent_names_shrink
        # The platform application token issued by the console. When using the application proxy identity, specify the proxied user by using opsUserId or opsUserCode based on the application configuration.
        self.app_token = app_token
        # The ID of the collaboration workspace, such as cg_123456.
        # 
        # This parameter is required.
        self.collaboration_group_id = collaboration_group_id
        # The workspace version in the management summary.
        # 
        # This parameter is required.
        self.expected_version = expected_version
        # The user code of the proxied user within the tenant. This parameter is used only when the application is configured to proxy by external user code.
        self.ops_user_code = ops_user_code
        # The WinNexo platform user ID of the proxied user. This parameter is used only when the application is configured to proxy by platform user ID.
        self.ops_user_id = ops_user_id
        # The ID of the target tenant. The caller must have access permissions for the target tenant. If this parameter is omitted, a valid tenant is resolved based on existing identity rules.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_names_shrink is not None:
            result['agentNames'] = self.agent_names_shrink

        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.expected_version is not None:
            result['expectedVersion'] = self.expected_version

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentNames') is not None:
            self.agent_names_shrink = m.get('agentNames')

        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('expectedVersion') is not None:
            self.expected_version = m.get('expectedVersion')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

