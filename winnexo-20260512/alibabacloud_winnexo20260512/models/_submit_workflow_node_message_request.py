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
        # 可选平台应用令牌，配合代理用户身份使用
        self.app_token = app_token
        # 协作空间ID
        # 
        # This parameter is required.
        self.collaboration_group_id = collaboration_group_id
        # 发给节点的文本正文，不可全为空白
        # 
        # This parameter is required.
        self.content = content
        # 工作项当前物理计划ID
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # 工作流节点key，取自ListInstanceNodes
        # 
        # This parameter is required.
        self.node_id = node_id
        # 代理用户编码，应用配置为 source_uid 时使用
        self.ops_user_code = ops_user_code
        # 代理平台用户ID，应用配置为 winnexo_uid 时使用
        self.ops_user_id = ops_user_id
        # 可选业务租户ID，取值须在调用身份可访问范围内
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

