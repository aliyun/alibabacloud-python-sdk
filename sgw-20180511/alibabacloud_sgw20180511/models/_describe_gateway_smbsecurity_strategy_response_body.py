# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeGatewaySMBSecurityStrategyResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        security_strategy: str = None,
        smb_encrypt_strategy: str = None,
        success: bool = None,
    ):
        # The status code. A status code of 200 indicates that the request is successful.
        self.code = code
        # The description of the request result.
        self.message = message
        # The request ID.
        self.request_id = request_id
        # The security level. Valid values:
        # - ClientNegotiated: Client negotiation.
        # - EnforceSigning: Enforced signing.
        self.security_strategy = security_strategy
        # The SMB encryption level. Valid values:
        # 
        # - ClientNegotiated: Client negotiation.
        # - EnforceEncryption: Enforced encryption (AES-128-CCM).
        self.smb_encrypt_strategy = smb_encrypt_strategy
        # Indicates whether the request is successful. Valid values:
        # 
        # - true: Successful.
        # 
        # - false: Failed.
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

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.security_strategy is not None:
            result['SecurityStrategy'] = self.security_strategy

        if self.smb_encrypt_strategy is not None:
            result['SmbEncryptStrategy'] = self.smb_encrypt_strategy

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecurityStrategy') is not None:
            self.security_strategy = m.get('SecurityStrategy')

        if m.get('SmbEncryptStrategy') is not None:
            self.smb_encrypt_strategy = m.get('SmbEncryptStrategy')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

