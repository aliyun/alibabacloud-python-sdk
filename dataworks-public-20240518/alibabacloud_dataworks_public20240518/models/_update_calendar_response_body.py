# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateCalendarResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        version: int = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The updated version number. The version number increments by 1 after each successful update. You can call the [ListCalendarVersions](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListCalendarVersions) operation to query the version history.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

