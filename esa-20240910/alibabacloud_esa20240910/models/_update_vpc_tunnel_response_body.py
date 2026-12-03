# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateVpcTunnelResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        status: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The status of the VPC tunnel.
        self.status = status
        # The ID of the VPC tunnel.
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

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

