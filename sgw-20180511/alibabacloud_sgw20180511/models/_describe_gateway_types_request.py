# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewayTypesRequest(DaraModel):
    def __init__(
        self,
        gateway_location: str = None,
        security_token: str = None,
    ):
        # The location of the gateway. Valid values:
        # 
        # - Cloud: a cloud gateway.
        # - On_Premise: an on-premises gateway.
        # 
        # This parameter is required.
        self.gateway_location = gateway_location
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_location is not None:
            result['GatewayLocation'] = self.gateway_location

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayLocation') is not None:
            self.gateway_location = m.get('GatewayLocation')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

