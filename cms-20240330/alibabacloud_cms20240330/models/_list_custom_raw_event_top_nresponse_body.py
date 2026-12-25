# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListCustomRawEventTopNResponseBody(DaraModel):
    def __init__(
        self,
        event_list: List[str] = None,
        request_id: str = None,
    ):
        # The list of the most recent raw events reported for the custom event integration, sorted by receive time in descending order.
        self.event_list = event_list
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.event_list is not None:
            result['eventList'] = self.event_list

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('eventList') is not None:
            self.event_list = m.get('eventList')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

