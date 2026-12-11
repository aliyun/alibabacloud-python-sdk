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
        # The digital employee ID. Use a decimal string.
        self.agent_id = agent_id
        # The business execution status code. The value is 200 if the operation is successful.
        self.code = code
        # Indicates whether the digital employee and the exclusive associations are deleted.
        self.deleted = deleted
        # The business result description. It contains error details if the operation fails.
        self.message = message
        # The tracking ID of the request.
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

