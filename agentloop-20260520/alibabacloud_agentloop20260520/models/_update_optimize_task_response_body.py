# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any

from darabonba.model import DaraModel

class UpdateOptimizeTaskResponseBody(DaraModel):
    def __init__(
        self,
        extra: Dict[str, Any] = None,
        request_id: str = None,
    ):
        # The version number and update time returned when saving managed backtesting configurations. Idempotent replays return the original receipt from the first save.
        self.extra = extra
        # The request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extra is not None:
            result['extra'] = self.extra

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('extra') is not None:
            self.extra = m.get('extra')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

