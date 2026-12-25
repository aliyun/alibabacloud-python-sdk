# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SetGatewaySMBSecurityStrategyRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        security_strategy: str = None,
        security_token: str = None,
        smb_encrypt_strategy: str = None,
    ):
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The security level. Valid values:
        # - ClientNegotiated: client negotiation
        # - EnforceSigning: enforced signing
        self.security_strategy = security_strategy
        self.security_token = security_token
        # The SMB encryption level. Valid values:
        # 
        # - ClientNegotiated: client negotiation
        # - EnforceEncryption: enforced encryption (AES-128-CCM)
        self.smb_encrypt_strategy = smb_encrypt_strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.security_strategy is not None:
            result['SecurityStrategy'] = self.security_strategy

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.smb_encrypt_strategy is not None:
            result['SmbEncryptStrategy'] = self.smb_encrypt_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('SecurityStrategy') is not None:
            self.security_strategy = m.get('SecurityStrategy')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('SmbEncryptStrategy') is not None:
            self.smb_encrypt_strategy = m.get('SmbEncryptStrategy')

        return self

