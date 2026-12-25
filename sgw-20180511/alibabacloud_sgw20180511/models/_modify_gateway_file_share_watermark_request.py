# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyGatewayFileShareWatermarkRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        index_id: str = None,
        security_token: str = None,
        watermark: int = None,
    ):
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The ID of the file share. You can obtain the ID by calling the DescribeGatewayFileShares operation.
        # 
        # This parameter is required.
        self.index_id = index_id
        self.security_token = security_token
        # The watermark. The value must be within the following range:
        # 
        # - Minimum value: 40.
        # - Maximum value: 90.
        # 
        # This parameter is required.
        self.watermark = watermark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.index_id is not None:
            result['IndexId'] = self.index_id

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.watermark is not None:
            result['Watermark'] = self.watermark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('IndexId') is not None:
            self.index_id = m.get('IndexId')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('Watermark') is not None:
            self.watermark = m.get('Watermark')

        return self

