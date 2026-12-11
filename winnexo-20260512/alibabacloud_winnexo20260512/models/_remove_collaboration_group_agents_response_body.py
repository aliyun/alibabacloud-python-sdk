# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveCollaborationGroupAgentsResponseBody(DaraModel):
    def __init__(
        self,
        affected_count: int = None,
        code: str = None,
        collaboration_group_id: str = None,
        message: str = None,
        request_id: str = None,
        version: int = None,
    ):
        # The actual number of digital employees added or removed.
        self.affected_count = affected_count
        # The business status code. A string value of 200 is returned upon success. Upon failure, an error code is returned to identify the cause.
        self.code = code
        # The ID of the collaboration workspace, such as cg_123456.
        self.collaboration_group_id = collaboration_group_id
        # The description of the business execution result. Upon failure, this field contains a description to help the caller identify the cause.
        self.message = message
        # The tracking ID of the request, which is used to troubleshoot call issues.
        self.request_id = request_id
        # The optimistic lock version of the main table for the workspace.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.affected_count is not None:
            result['affectedCount'] = self.affected_count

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
        if m.get('affectedCount') is not None:
            self.affected_count = m.get('affectedCount')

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

