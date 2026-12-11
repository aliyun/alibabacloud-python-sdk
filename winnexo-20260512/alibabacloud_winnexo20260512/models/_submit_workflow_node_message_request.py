# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitWorkflowNodeMessageRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        collaboration_group_id: str = None,
        content: str = None,
        instance_id: str = None,
        node_id: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # The optional platform application token used with a proxy user identity.
        self.app_token = app_token
        # The collaboration workspace ID.
        # 
        # This parameter is required.
        self.collaboration_group_id = collaboration_group_id
        # The text content sent to the node. The content cannot be entirely blank.
        # 
        # This parameter is required.
        self.content = content
        # The current physical plan ID of the work item.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The key of the workflow node. You can obtain this value from ListInstanceNodes.
        # 
        # This parameter is required.
        self.node_id = node_id
        # The proxy user code. This parameter is used when the application is configured with source_uid.
        self.ops_user_code = ops_user_code
        # The proxy platform user ID. This parameter is used when the application is configured with winnexo_uid.
        self.ops_user_id = ops_user_id
        # The optional business tenant ID. The value must be within the access scope of the caller identity.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.content is not None:
            result['content'] = self.content

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.node_id is not None:
            result['nodeId'] = self.node_id

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

