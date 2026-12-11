# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAgentResponseBody(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        code: str = None,
        message: str = None,
        request_id: str = None,
        updated: bool = None,
    ):
        # The ID of the digital employee. Use a decimal string.
        self.agent_id = agent_id
        # The business execution status code. The value is 200 when the request is successful.
        self.code = code
        # The business result description.
        self.message = message
        # The unique identifier of the request, which can be used for troubleshooting.
        self.request_id = request_id
        # Indicates whether the digital employee configuration has been saved.
        self.updated = updated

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

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.updated is not None:
            result['updated'] = self.updated

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('updated') is not None:
            self.updated = m.get('updated')

        return self

