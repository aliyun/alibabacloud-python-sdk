# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteVpcTunnelRequest(DaraModel):
    def __init__(
        self,
        vpc_tunnel_id: int = None,
    ):
        # The ID of the VPC tunnel. The tunnel must be in the active state, and its routes must not be referenced by DNS records or source address pools.
        # 
        # This parameter is required.
        self.vpc_tunnel_id = vpc_tunnel_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

