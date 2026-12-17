# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ChangeZoneDnsGroupRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dns_group: str = None,
        zone_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request. You can generate the parameter value from your client to ensure that the value is unique across different requests. The ClientToken parameter only supports ASCII characters and cannot exceed 64 characters in length. For more information, see How to ensure idempotence.
        self.client_token = client_token
        # The built-in authoritative location zone. Valid values:
        # - NORMAL_ZONE: Normal zone.
        # - FAST_ZONE: Accelerated zone.
        # > <props="china">Starting April 30, 2025 (UTC+8), when users who newly activate Alibaba Cloud DNS PrivateZone create a zone, the zone is set to an accelerated zone by default.
        # 
        # This parameter is required.
        self.dns_group = dns_group
        # The global ID of the zone.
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

        if self.dns_group is not None:
            result['DnsGroup'] = self.dns_group

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DnsGroup') is not None:
            self.dns_group = m.get('DnsGroup')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

