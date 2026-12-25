# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExpandCacheDiskRequest(DaraModel):
    def __init__(
        self,
        gateway_id: str = None,
        local_file_path: str = None,
        new_size_in_gb: int = None,
        security_token: str = None,
    ):
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The internal device name of the cache disk. You can call the DescribeGatewayCaches operation to query the internal device name of the cache disk.
        # 
        # This parameter is required.
        self.local_file_path = local_file_path
        # The capacity of the cache disk after it is scaled out. Unit: GB. The following requirements must be met:
        # 
        # - The capacity of the cache disk after it is scaled out cannot be smaller than the original capacity. You cannot scale in a cache disk.
        # - The maximum capacity of a cache disk for a Basic gateway is 4 TB. The maximum capacity of a cache disk for a Medium gateway is 8 TB. The maximum capacity of a cache disk for an Enhanced or Performance gateway is 32 TB.
        # - The minimum capacity of a cache disk for a file gateway is 40 GB. The minimum capacity of a cache disk for an iSCSI gateway is 20 GB.
        # 
        # This parameter is required.
        self.new_size_in_gb = new_size_in_gb
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.local_file_path is not None:
            result['LocalFilePath'] = self.local_file_path

        if self.new_size_in_gb is not None:
            result['NewSizeInGB'] = self.new_size_in_gb

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('LocalFilePath') is not None:
            self.local_file_path = m.get('LocalFilePath')

        if m.get('NewSizeInGB') is not None:
            self.new_size_in_gb = m.get('NewSizeInGB')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

