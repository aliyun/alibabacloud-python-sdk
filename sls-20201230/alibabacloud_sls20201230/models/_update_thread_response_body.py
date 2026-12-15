# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateThreadResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        thread_id: str = None,
        version: int = None,
    ):
        # The ID of the request. You can use this ID to locate the call for troubleshooting.
        self.request_id = request_id
        # Id of the request
        self.thread_id = thread_id
        # The version number of the thread after the update.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

