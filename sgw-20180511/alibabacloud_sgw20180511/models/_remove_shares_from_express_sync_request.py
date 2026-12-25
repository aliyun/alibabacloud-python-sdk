# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveSharesFromExpressSyncRequest(DaraModel):
    def __init__(
        self,
        express_sync_id: str = None,
        gateway_shares: str = None,
        security_token: str = None,
    ):
        # The ID of the express synchronization group.
        # 
        # This parameter is required.
        self.express_sync_id = express_sync_id
        # The names of the gateway shares. You can delete multiple shares. The JSON format is:
        # 
        # - {"Gateway ID 1":"Share 1,Share 2","Gateway ID 2":"Share 1,Share 2"}
        # 
        # This parameter is required.
        self.gateway_shares = gateway_shares
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.express_sync_id is not None:
            result['ExpressSyncId'] = self.express_sync_id

        if self.gateway_shares is not None:
            result['GatewayShares'] = self.gateway_shares

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpressSyncId') is not None:
            self.express_sync_id = m.get('ExpressSyncId')

        if m.get('GatewayShares') is not None:
            self.gateway_shares = m.get('GatewayShares')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

