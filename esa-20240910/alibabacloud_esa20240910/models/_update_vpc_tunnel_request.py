# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateVpcTunnelRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        vpc_tunnel_id: int = None,
    ):
        # The description of the VPC tunnel. The description can be up to 512 characters in length.
        # 
        # This parameter is required.
        self.description = description
        # The ID of the VPC tunnel.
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
        if self.description is not None:
            result['Description'] = self.description

        if self.vpc_tunnel_id is not None:
            result['VpcTunnelId'] = self.vpc_tunnel_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('VpcTunnelId') is not None:
            self.vpc_tunnel_id = m.get('VpcTunnelId')

        return self

