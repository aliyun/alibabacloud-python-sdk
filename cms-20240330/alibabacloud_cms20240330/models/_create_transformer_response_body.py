# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateTransformerResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        transformer_id: str = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The ID of the created event processing flow.
        self.transformer_id = transformer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.transformer_id is not None:
            result['transformerId'] = self.transformer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('transformerId') is not None:
            self.transformer_id = m.get('transformerId')

        return self

