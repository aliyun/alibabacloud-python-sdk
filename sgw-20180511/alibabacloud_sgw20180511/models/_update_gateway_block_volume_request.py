# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateGatewayBlockVolumeRequest(DaraModel):
    def __init__(
        self,
        chap_enabled: bool = None,
        chap_in_password: str = None,
        chap_in_user: str = None,
        gateway_id: str = None,
        index_id: str = None,
        security_token: str = None,
        size: int = None,
    ):
        # Specifies whether to enable Challenge-Handshake Authentication Protocol (CHAP) authentication for the iSCSI volume. Inbound CHAP is supported. Valid values:
        # 
        # - false (default): CHAP authentication is disabled.
        # - true: CHAP authentication is enabled.
        self.chap_enabled = chap_enabled
        # The password for inbound CHAP authentication when CHAP authentication is enabled for the iSCSI volume. The password must be 12 to 16 characters in length and can contain letters, digits, and the following special characters: !, @, #, $, %, ^, &, and \*.
        # 
        # > This parameter is invalid when CHAP authentication is disabled.
        self.chap_in_password = chap_in_password
        # The username for inbound CHAP authentication when CHAP authentication is enabled for the iSCSI volume. The username must be 1 to 32 characters in length and can contain letters and digits.
        # 
        # > This parameter is invalid when CHAP authentication is disabled.
        self.chap_in_user = chap_in_user
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The index ID. You can call the DescribeGatewayBlockVolumes operation to query the index ID.
        # 
        # This parameter is required.
        self.index_id = index_id
        self.security_token = security_token
        # The size of the block volume. Unit: GB. Valid values: 1 to 262144. Default value: 100.
        # 
        # > This parameter is invalid when recovery is enabled.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.chap_enabled is not None:
            result['ChapEnabled'] = self.chap_enabled

        if self.chap_in_password is not None:
            result['ChapInPassword'] = self.chap_in_password

        if self.chap_in_user is not None:
            result['ChapInUser'] = self.chap_in_user

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChapEnabled') is not None:
            self.chap_enabled = m.get('ChapEnabled')

        if m.get('ChapInPassword') is not None:
            self.chap_in_password = m.get('ChapInPassword')

        if m.get('ChapInUser') is not None:
            self.chap_in_user = m.get('ChapInUser')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

