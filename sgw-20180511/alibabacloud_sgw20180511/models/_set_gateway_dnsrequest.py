# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetGatewayDNSRequest(DaraModel):
    def __init__(
        self,
        dns_server: str = None,
        gateway_id: str = None,
        security_token: str = None,
    ):
        # The IP addresses of the DNS servers. If you specify multiple IP addresses, separate them with commas.
        # 
        # This parameter is required.
        self.dns_server = dns_server
        # The gateway ID.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dns_server is not None:
            result['DnsServer'] = self.dns_server

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DnsServer') is not None:
            self.dns_server = m.get('DnsServer')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

