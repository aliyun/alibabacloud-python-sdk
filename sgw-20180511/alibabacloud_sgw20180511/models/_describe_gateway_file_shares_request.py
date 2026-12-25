# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewayFileSharesRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        index_id: str = None,
        refresh: bool = None,
        security_token: str = None,
    ):
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The ID of the file sharing. If this field is empty, the configuration information of all file sharing on the gateway is enumerated.
        self.index_id = index_id
        # Specifies whether the Refresh Cache is forcibly executed. Default value: false.
        self.refresh = refresh
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.refresh is not None:
            result['Refresh'] = self.refresh

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('Refresh') is not None:
            self.refresh = m.get('Refresh')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

