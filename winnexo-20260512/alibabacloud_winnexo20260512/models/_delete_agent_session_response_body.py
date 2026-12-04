# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class DeleteAgentSessionResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        deleted: bool = None,
        detail: Dict[str, Any] = None,
        env: str = None,
        message: str = None,
        request_id: str = None,
        session_id: str = None,
    ):
        # 业务状态码；成功为 200，失败时为对应错误码
        self.code = code
        # 是否删除成功
        self.deleted = deleted
        # CodeAgent 返回的删除结果详情；无详情时为空
        self.detail = detail
        # 实际执行删除的 CodeAgent 环境标识
        self.env = env
        # 错误描述；成功时为空字符串
        self.message = message
        # 请求追踪 ID，用于定位本次调用
        self.request_id = request_id
        # 已执行删除的 CodeAgent Session ID
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.deleted is not None:
            result['deleted'] = self.deleted

        if self.detail is not None:
            result['detail'] = self.detail

        if self.env is not None:
            result['env'] = self.env

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('deleted') is not None:
            self.deleted = m.get('deleted')

        if m.get('detail') is not None:
            self.detail = m.get('detail')

        if m.get('env') is not None:
            self.env = m.get('env')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        return self

