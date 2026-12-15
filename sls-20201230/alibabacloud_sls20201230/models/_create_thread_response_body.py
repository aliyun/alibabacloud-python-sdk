# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateThreadResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        thread_id: str = None,
    ):
        # The ID of the request, which is used to locate the call during troubleshooting.
        self.request_id = request_id
        # The ID of the newly created thread. It is used when you initiate a conversation by calling CreateChat, or when you query, modify, or delete the thread.
        self.thread_id = thread_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        return self

