# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CountIntegrationEventResponseBody(DaraModel):
    def __init__(
        self,
        data: int = None,
        request_id: str = None,
    ):
        # The number of access event records for the specified integration access policy over the last 24 hours. The value is `0` if no matching records are found or if the event count query fails.
        self.data = data
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

