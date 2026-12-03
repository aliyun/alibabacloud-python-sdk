# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateVpcTunnelResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        status: str = None,
        tunnel_route_ids: List[int] = None,
        vpc_tunnel_id: int = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The VPC tunnel status.
        self.status = status
        # The list of tunnel route IDs.
        self.tunnel_route_ids = tunnel_route_ids
        # The VPC tunnel ID.
        self.vpc_tunnel_id = vpc_tunnel_id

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

        if self.tunnel_route_ids is not None:
            result['TunnelRouteIds'] = self.tunnel_route_ids

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TunnelRouteIds') is not None:
            self.tunnel_route_ids = m.get('TunnelRouteIds')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

