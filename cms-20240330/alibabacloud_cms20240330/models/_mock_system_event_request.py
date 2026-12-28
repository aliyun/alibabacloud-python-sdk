# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MockSystemEventRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
    ):
        # The system event to simulate, passed as a JSON object string. Specify non-empty strings for `product` (the product code), `name` (the system event name, such as `Instance:StateChange`), and `resourceId` (the associated resource identifier). Provide a non-null `content` (the event details) based on the selected event. `regionId` specifies the ID of the region associated with the event, and `instanceName` specifies the name of the associated instance.
        self.body = body

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        return self

