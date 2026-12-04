# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteAgentResponseBody(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        code: str = None,
        deleted: bool = None,
        message: str = None,
        request_id: str = None,
    ):
        # 数字员工 ID，使用十进制字符串
        self.agent_id = agent_id
        # 业务执行状态码，成功时为 200
        self.code = code
        # 是否已删除数字员工和专属关联
        self.deleted = deleted
        # 业务结果描述，失败时包含错误说明
        self.message = message
        # 本次请求的追踪标识
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.code is not None:
            result['code'] = self.code

        if self.deleted is not None:
            result['deleted'] = self.deleted

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('deleted') is not None:
            self.deleted = m.get('deleted')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

