# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateCollaborationGroupAgentsResponseBody(DaraModel):
    def __init__(
        self,
        agent_names: List[str] = None,
        code: str = None,
        collaboration_group_id: str = None,
        message: str = None,
        request_id: str = None,
        version: int = None,
    ):
        # The complete list of technical names of the digital employees after the update.
        self.agent_names = agent_names
        # The business status code. A string value of 200 is returned for success. For failures, use the error code to identify the cause.
        self.code = code
        # The ID of the collaboration workspace, such as cg_123456.
        self.collaboration_group_id = collaboration_group_id
        # The description of the business execution result. For failures, this field contains a description to help the caller locate the cause.
        self.message = message
        # The tracking ID of the request, which is used to troubleshoot call issues.
        self.request_id = request_id
        # The optimistic lock version of the workspace main table.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_names is not None:
            result['agentNames'] = self.agent_names

        if self.code is not None:
            result['code'] = self.code

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentNames') is not None:
            self.agent_names = m.get('agentNames')

        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

