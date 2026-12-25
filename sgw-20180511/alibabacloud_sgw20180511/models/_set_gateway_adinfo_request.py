# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetGatewayADInfoRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        is_enabled: bool = None,
        password: str = None,
        security_token: str = None,
        server_ip: str = None,
        username: str = None,
    ):
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # Specifies whether to enable the AD server. Valid values:
        # 
        # - true: enables the AD server.
        # - false (default): purges the AD server information.
        # 
        # >Notice: 
        # 
        # - If you want to enable the AD server, all parameters are required.
        # - If you want to disable the AD server, you only need to set IsEnabled to false.
        # 
        # </notice>
        self.is_enabled = is_enabled
        # The password that is used to connect to the AD server. Valid values:
        # 
        # - If IsEnabled is set to false, you can leave this parameter empty.
        # - If IsEnabled is set to true, this parameter is required.
        self.password = password
        self.security_token = security_token
        # The IP address of the AD server. Valid values:
        # 
        # - If IsEnabled is set to false, you can leave this parameter empty.
        # - If IsEnabled is set to true, this parameter is required. You must enter a valid IP address that consists of digits and periods (.).
        self.server_ip = server_ip
        # The username that is used to connect to the AD server. Valid values:
        # 
        # - If IsEnabled is set to false, you can leave this parameter empty.
        # - If IsEnabled is set to true, this parameter is required.
        self.username = username

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.is_enabled is not None:
            result['IsEnabled'] = self.is_enabled

        if self.password is not None:
            result['Password'] = self.password

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.server_ip is not None:
            result['ServerIp'] = self.server_ip

        if self.username is not None:
            result['Username'] = self.username

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IsEnabled') is not None:
            self.is_enabled = m.get('IsEnabled')

        if m.get('Password') is not None:
            self.password = m.get('Password')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ServerIp') is not None:
            self.server_ip = m.get('ServerIp')

        if m.get('Username') is not None:
            self.username = m.get('Username')

        return self

