# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateRayHistoryServerResponseBody(DaraModel):
    def __init__(
        self,
        ray_history_server_id: str = None,
        request_id: str = None,
    ):
        # The ID of the created Ray History Server.
        self.ray_history_server_id = ray_history_server_id
        # The ID of the request. You can use this ID for troubleshooting and support.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ray_history_server_id is not None:
            result['RayHistoryServerId'] = self.ray_history_server_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RayHistoryServerId') is not None:
            self.ray_history_server_id = m.get('RayHistoryServerId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

