# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCollaborationGroupResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        collaboration_group_id: str = None,
        goal: str = None,
        message: str = None,
        name: str = None,
        request_id: str = None,
        version: int = None,
    ):
        # The business status code. Returns the string 200 upon success. Use the error code to identify the cause upon failure.
        self.code = code
        # The ID of the collaboration workspace, such as cg_123456.
        self.collaboration_group_id = collaboration_group_id
        # The current workspace goal. Empty if not set.
        self.goal = goal
        # The description of the business execution result. Contains a description for the caller to locate the cause upon failure.
        self.message = message
        # The current workspace name.
        self.name = name
        # The tracking ID of the request, used to troubleshoot call issues.
        self.request_id = request_id
        # The optimistic locking version of the workspace main table.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.collaboration_group_id is not None:
            result['collaborationGroupId'] = self.collaboration_group_id

        if self.goal is not None:
            result['goal'] = self.goal

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('collaborationGroupId') is not None:
            self.collaboration_group_id = m.get('collaborationGroupId')

        if m.get('goal') is not None:
            self.goal = m.get('goal')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

