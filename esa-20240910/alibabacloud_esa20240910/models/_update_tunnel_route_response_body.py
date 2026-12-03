# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateTunnelRouteResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        status: str = None,
        tunnel_route_id: int = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The status of the tunnel route.
        self.status = status
        # The ID of the tunnel route.
        self.tunnel_route_id = tunnel_route_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.tunnel_route_id is not None:
            result['TunnelRouteId'] = self.tunnel_route_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TunnelRouteId') is not None:
            self.tunnel_route_id = m.get('TunnelRouteId')

        return self

