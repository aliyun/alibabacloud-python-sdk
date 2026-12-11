# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAgentResponseBody(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        code: str = None,
        message: str = None,
        operating_object_name: str = None,
        request_id: str = None,
    ):
        # The ID of the digital employee, represented as a decimal string.
        self.agent_id = agent_id
        # The business execution status code. The value is 200 when the request is successful.
        self.code = code
        # The description of the business result.
        self.message = message
        # The technical name of the digital employee.
        self.operating_object_name = operating_object_name
        # The unique identifier of the request, which can be used for troubleshooting.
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

        if self.message is not None:
            result['message'] = self.message

        if self.operating_object_name is not None:
            result['operatingObjectName'] = self.operating_object_name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('operatingObjectName') is not None:
            self.operating_object_name = m.get('operatingObjectName')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

