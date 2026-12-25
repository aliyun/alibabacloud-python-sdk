# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteGatewayFileSharesRequest(DaraModel):
    def __init__(
        self,
        force: bool = None,
        gateway_id: str = None,
        index_id: str = None,
        security_token: str = None,
    ):
        # Specifies whether to force delete the file share. Valid values:
        # 
        # - true: Force deletes the file share even if data synchronization is incomplete. Use this option with caution.
        # 
        # - false (default): Does not delete the file share if data synchronization is incomplete.
        self.force = force
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The ID of the file share. You can call the DescribeGatewayFileShares operation to query the IDs of file shares.
        # 
        # This parameter is required.
        self.index_id = index_id
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.force is not None:
            result['Force'] = self.force

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Force') is not None:
            self.force = m.get('Force')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

