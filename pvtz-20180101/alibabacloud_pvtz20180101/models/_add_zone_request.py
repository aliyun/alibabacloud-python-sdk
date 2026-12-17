# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddZoneRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dns_group: str = None,
        lang: str = None,
        proxy_pattern: str = None,
        resource_group_id: str = None,
        zone_name: str = None,
        zone_tag: str = None,
        zone_type: str = None,
    ):
        # The client token that ensures the idempotence of the request. Generate a token on your client to ensure that the token is unique across different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # The location zone of the built-in authoritative zone. Valid values:
        # 
        # - **NORMAL_ZONE**: Normal zone. DNS query responses are cached. The system queries the built-in authoritative normal zone only when a cache miss occurs. DNS record changes take effect based on the time-to-live (TTL). Custom line resolution and weighted resolution are not supported.
        # - **FAST_ZONE**: Fast zone. Recommended. The system directly responds to DNS queries with the lowest resolution latency. Record changes take effect in real time. Custom line resolution and weighted resolution are supported.
        # 
        # Default value: **NORMAL_ZONE**.
        # 
        # >The built-in authoritative accelerated zone is located before the cache module, and resolution results are not cached. Enable [NSCD for ECS](https://help.aliyun.com/document_detail/2592999.html) to reduce the increase in DNS queries caused by the lack of local cache, thereby avoiding excessive additional costs.                         
        # 
        # ><props="china">Starting April 30, 2025 (UTC+8), when users who newly activate Alibaba Cloud DNS PrivateZone add a zone, the zone is set to an accelerated zone by default.
        self.dns_group = dns_group
        # The language of the response. Valid values:
        # 
        # * **zh**: Chinese.
        # 
        # * **en**: English.
        # 
        # Default value: **en**.
        self.lang = lang
        # Specifies whether to enable the recursive proxy for subdomains. Valid values:
        # - **ZONE**: Disabled. When a DNS query is made for a non-existent subdomain under this domain name, NXDOMAIN is directly returned to indicate that the subdomain does not exist.
        # - **RECORD**: Enabled. When a DNS query is made for a non-existent subdomain under this domain name, the system sequentially queries the forwarding and recursive resolution modules, and responds to the DNS query with the final resolution result.
        # 
        # Default value: **ZONE**.
        self.proxy_pattern = proxy_pattern
        # The ID of the resource group.
        self.resource_group_id = resource_group_id
        # The name of the zone to add.
        self.zone_name = zone_name
        # This parameter is not available to users. Do not specify a value for this parameter.
        self.zone_tag = zone_tag
        # This parameter is not available to users. Do not specify a value for this parameter.
        self.zone_type = zone_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dns_group is not None:
            result['DnsGroup'] = self.dns_group

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.proxy_pattern is not None:
            result['ProxyPattern'] = self.proxy_pattern

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.zone_name is not None:
            result['ZoneName'] = self.zone_name

        if self.zone_tag is not None:
            result['ZoneTag'] = self.zone_tag

        if self.zone_type is not None:
            result['ZoneType'] = self.zone_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DnsGroup') is not None:
            self.dns_group = m.get('DnsGroup')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ProxyPattern') is not None:
            self.proxy_pattern = m.get('ProxyPattern')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ZoneName') is not None:
            self.zone_name = m.get('ZoneName')

        if m.get('ZoneTag') is not None:
            self.zone_tag = m.get('ZoneTag')

        if m.get('ZoneType') is not None:
            self.zone_type = m.get('ZoneType')

        return self

