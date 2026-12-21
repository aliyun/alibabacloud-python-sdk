# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PublishDashboardVersionResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        revision: str = None,
    ):
        # The unique identity of the request. This ID is used for Tracing Analysis and troubleshooting.
        self.request_id = request_id
        # The incremented Revision of the dashboard after a successful publish. Pass this value as ExpectedRevision in subsequent write operations.
        self.revision = revision

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.revision is not None:
            result['Revision'] = self.revision

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        return self

