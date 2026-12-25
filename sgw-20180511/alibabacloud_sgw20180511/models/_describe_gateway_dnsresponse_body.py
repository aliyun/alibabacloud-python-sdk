# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewayDNSResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        dns_server: str = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The list of the IP addresses of the DNS servers. The IP addresses are separated by commas.
        self.dns_server = dns_server
        # The description of the request result.
        self.message = message
        # The ID of the request.
        self.request_id = request_id
        # Indicates whether the request was successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.dns_server is not None:
            result['DnsServer'] = self.dns_server

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('DnsServer') is not None:
            self.dns_server = m.get('DnsServer')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

