# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteTunnelRouteRequest(DaraModel):
    def __init__(
        self,
        tunnel_route_id: int = None,
    ):
        # The ID of the tunnel route. Both the route and its parent tunnel must be in the active state, and the route must not be referenced.
        # 
        # This parameter is required.
        self.tunnel_route_id = tunnel_route_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.tunnel_route_id is not None:
            result['TunnelRouteId'] = self.tunnel_route_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TunnelRouteId') is not None:
            self.tunnel_route_id = m.get('TunnelRouteId')

        return self

