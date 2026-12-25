# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RestartFileSharesRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        security_token: str = None,
        share_protocol: str = None,
    ):
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        self.security_token = security_token
        # The type of file sharing. Valid values:
        # 
        # - SMB
        # 
        # - NFS
        # 
        # This parameter is required.
        self.share_protocol = share_protocol

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.share_protocol is not None:
            result['ShareProtocol'] = self.share_protocol

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ShareProtocol') is not None:
            self.share_protocol = m.get('ShareProtocol')

        return self

