# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateRecursionZoneProxyPatternRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        proxy_pattern: str = None,
        zone_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can generate the value on the client side. Ensure that the value is unique across different requests and does not exceed 64 ASCII characters in length.
        self.client_token = client_token
        # Specifies whether to enable the recursive proxy for subdomains. Valid values:
        # 
        # - zone: Disabled. When a query is made for a non-existent subdomain under the domain name, NXDOMAIN is directly returned to indicate that the subdomain does not exist.
        # - record: Enabled. When a query is made for a non-existent subdomain under the domain name, the system sequentially queries the forwarding and recursive modules, and responds to the resolution request with the final resolution result.
        self.proxy_pattern = proxy_pattern
        # The ID of the zone.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.proxy_pattern is not None:
            result['ProxyPattern'] = self.proxy_pattern

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('ProxyPattern') is not None:
            self.proxy_pattern = m.get('ProxyPattern')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

