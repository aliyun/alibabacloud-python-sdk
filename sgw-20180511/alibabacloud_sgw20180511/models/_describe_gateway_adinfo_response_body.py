# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewayADInfoResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        domain_name: str = None,
        is_enabled: bool = None,
        message: str = None,
        request_id: str = None,
        server_ip: str = None,
        success: bool = None,
        username: str = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The domain name used to connect to the AD server.
        self.domain_name = domain_name
        # Indicates whether the AD server is enabled. Valid values:
        # 
        # - true: The AD server is enabled.
        # 
        # - false: The AD server is disabled.
        self.is_enabled = is_enabled
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The IP address of the AD server.
        self.server_ip = server_ip
        # The call result. Valid values:
        # - true: The request is successful.                                
        # - false: The request failed.
        self.success = success
        # The domain administrator username.
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.is_enabled is not None:
            result['IsEnabled'] = self.is_enabled

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.server_ip is not None:
            result['ServerIp'] = self.server_ip

        if self.success is not None:
            result['Success'] = self.success

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('IsEnabled') is not None:
            self.is_enabled = m.get('IsEnabled')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ServerIp') is not None:
            self.server_ip = m.get('ServerIp')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

