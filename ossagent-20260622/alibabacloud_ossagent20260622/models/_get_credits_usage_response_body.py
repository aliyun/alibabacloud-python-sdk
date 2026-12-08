# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCreditsUsageResponseBody(DaraModel):
    def __init__(
        self,
        credits: float = None,
        request_id: str = None,
    ):
        # The monthly cumulative credits usage.
        self.credits = credits
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.credits is not None:
            result['credits'] = self.credits

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('credits') is not None:
            self.credits = m.get('credits')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

