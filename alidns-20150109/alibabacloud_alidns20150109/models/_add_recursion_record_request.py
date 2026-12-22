# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddRecursionRecordRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        priority: int = None,
        request_source: str = None,
        rr: str = None,
        ttl: int = None,
        type: str = None,
        user_client_ip: str = None,
        value: str = None,
        weight: int = None,
        zone_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can generate the value on your client, but you must ensure that it is unique among different requests. The token can only contain ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # The priority of the MX record. A smaller value indicates a higher priority. Valid values: 1 to 99.
        self.priority = priority
        # The DNS resolution line. Default value: **default**. For more information, see:
        # 
        # <props="china">[DNS resolution lines](https://help.aliyun.com/document_detail/29807.html)
        # 
        # <props="intl">[DNS resolution lines](https://www.alibabacloud.com/help/zh/doc-detail/29807.htm)
        self.request_source = request_source
        # The host record. The host record is the prefix of the domain name. Common values include www, @, * (wildcard DNS resolution), and mail (commonly used for email).
        # 
        # For example, to resolve @.example.com, set the host record to "@" instead of leaving it empty.
        self.rr = rr
        # The time-to-live (TTL) of the DNS record in the local cache. Valid values: 5, 30, 60, 3600 (1 hour), 43200 (12 hours), and 86400 (24 hours). Unit: seconds. Default value: 60.
        self.ttl = ttl
        # The type of the DNS record. Valid values:
        # - A: IPv4 record. Maps a domain name to an IPv4 address.
        # - AAAA: IPv6 record. Maps a domain name to an IPv6 address.
        # - CNAME: Canonical name record. Points a domain name to another domain name.
        # - MX: Mail exchange record. Points a domain name to a mail server address.
        # - TXT: Text record. Stores arbitrary human-readable text.
        # - SRV: Service record. Identifies a server that provides a specific service and is commonly used in directory management for Microsoft systems.
        # - NS: Name server record. Delegates a subdomain to another DNS service provider for resolution.
        # - CAA: Certification Authority Authorization record. Restricts the certificate authorities that can issue certificates for a domain name.
        # - URL: URL forwarding record. Redirects a domain name to another existing website.
        # - SVCB: Service binding record. Discloses supported protocols and service parameters through DNS records for service discovery.
        # - HTTPS: HTTPS record. Specifies secure HTTPS connection protocols and the optimal service site address for HTTPS services.
        self.type = type
        # The IP address of the client.
        self.user_client_ip = user_client_ip
        # The value of the DNS record. Specify the value based on the DNS record type.
        self.value = value
        # The weight of the DNS record. Valid values: integers from 1 to 100. Default value: 1. You can set different weights for addresses to return them based on the weight ratio in DNS queries.
        self.weight = weight
        # The zone ID.
        # 
        # This parameter is required.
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

        if self.priority is not None:
            result['Priority'] = self.priority

        if self.request_source is not None:
            result['RequestSource'] = self.request_source

        if self.rr is not None:
            result['Rr'] = self.rr

        if self.ttl is not None:
            result['Ttl'] = self.ttl

        if self.type is not None:
            result['Type'] = self.type

        if self.user_client_ip is not None:
            result['UserClientIp'] = self.user_client_ip

        if self.value is not None:
            result['Value'] = self.value

        if self.weight is not None:
            result['Weight'] = self.weight

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Priority') is not None:
            self.priority = m.get('Priority')

        if m.get('RequestSource') is not None:
            self.request_source = m.get('RequestSource')

        if m.get('Rr') is not None:
            self.rr = m.get('Rr')

        if m.get('Ttl') is not None:
            self.ttl = m.get('Ttl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('UserClientIp') is not None:
            self.user_client_ip = m.get('UserClientIp')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Weight') is not None:
            self.weight = m.get('Weight')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

