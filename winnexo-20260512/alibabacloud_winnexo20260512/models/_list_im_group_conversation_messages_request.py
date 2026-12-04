# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListImGroupConversationMessagesRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        conversation_id: str = None,
        cursor: str = None,
        limit: int = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        tenant_id: str = None,
    ):
        # 应用代理用户调用时使用的应用令牌。使用签发给当前应用的令牌，并按应用配置提供对应的代理用户标识。示例已脱敏。
        self.app_token = app_token
        # 已绑定 IM 群的 Winnexo 会话 ID，长度为 1–128 个字符，不含空白。
        # 
        # This parameter is required.
        self.conversation_id = conversation_id
        # 将同一会话上一页返回的 nextCursor 原样传入，以读取更早一页。只传 cursor 时每页最多返回 50 个时间线条目。
        self.cursor = cursor
        # 每页时间线条目数，范围为 1–100。一组问答计为一个条目。只传 limit 时从最新一页开始读取。
        self.limit = limit
        # 应用配置为来源用户标识时，填写该租户内被代理用户的唯一编码。与 opsUserId 二选一。
        self.ops_user_code = ops_user_code
        # 应用配置为 Winnexo 用户 ID 时填写被代理用户的十进制 ID。与 opsUserCode 二选一。
        self.ops_user_id = ops_user_id
        # 目标业务租户 ID。省略时由当前调用身份解析。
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

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.cursor is not None:
            result['cursor'] = self.cursor

        if self.limit is not None:
            result['limit'] = self.limit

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

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('cursor') is not None:
            self.cursor = m.get('cursor')

        if m.get('limit') is not None:
            self.limit = m.get('limit')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

