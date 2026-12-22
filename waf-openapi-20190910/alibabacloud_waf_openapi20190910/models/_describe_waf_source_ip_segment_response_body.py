# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeWafSourceIpSegmentResponseBody(DaraModel):
    def __init__(
        self,
        ip_v6s: str = None,
        ips: str = None,
        request_id: str = None,
    ):
        # The list of CIDR blocks of back-to-origin IP addresses used by IPv6 protection clusters.
        self.ip_v6s = ip_v6s
        # The list of CIDR blocks of back-to-origin IP addresses used by IPv4 protection clusters.
        self.ips = ips
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip_v6s is not None:
            result['IpV6s'] = self.ip_v6s

        if self.ips is not None:
            result['Ips'] = self.ips

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IpV6s') is not None:
            self.ip_v6s = m.get('IpV6s')

        if m.get('Ips') is not None:
            self.ips = m.get('Ips')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

