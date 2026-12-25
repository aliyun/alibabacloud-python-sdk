# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteGatewayCacheDiskRequest(DaraModel):
    def __init__(
        self,
        cache_id: str = None,
        gateway_id: str = None,
        local_file_path: str = None,
        security_token: str = None,
    ):
        # The ID of the cache disk. You can obtain the ID by calling the DescribeGatewayCaches operation.
        # 
        # This parameter is required.
        self.cache_id = cache_id
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The internal device name of the cache disk. You can obtain the name by calling the DescribeGatewayCaches operation.
        # 
        # This parameter is required.
        self.local_file_path = local_file_path
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_id is not None:
            result['CacheId'] = self.cache_id

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.local_file_path is not None:
            result['LocalFilePath'] = self.local_file_path

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CacheId') is not None:
            self.cache_id = m.get('CacheId')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('LocalFilePath') is not None:
            self.local_file_path = m.get('LocalFilePath')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

