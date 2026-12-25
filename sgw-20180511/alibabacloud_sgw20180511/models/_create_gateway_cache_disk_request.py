# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateGatewayCacheDiskRequest(DaraModel):
    def __init__(
        self,
        cache_disk_category: str = None,
        cache_disk_size_in_gb: int = None,
        gateway_id: str = None,
        performance_level: str = None,
        security_token: str = None,
    ):
        # The type of the cache disk. Only ESSDs are supported. Set the value to cloud_essd.
        self.cache_disk_category = cache_disk_category
        # The capacity of the cache disk. Unit: GB. The capacity requirements for the cache disk are as follows:
        # - For a Basic Edition gateway, the cache disk capacity ranges from 40 GB to 4,096 GB.
        # - For a Standard Edition gateway, the cache disk capacity ranges from 40 GB to 8,192 GB.
        # - For an Enhanced Edition or Performance Edition gateway, the cache disk capacity ranges from 40 GB to 32,768 GB.
        # - If CacheDiskCategory is set to cloud_essd and PerformanceLevel is set to PL2, the minimum cache disk capacity is 461 GB.
        # - If CacheDiskCategory is set to cloud_essd and PerformanceLevel is set to PL3, the minimum cache disk capacity is 1,261 GB.
        # 
        # This parameter is required.
        self.cache_disk_size_in_gb = cache_disk_size_in_gb
        # The ID of the gateway.
        # 
        # This parameter is required.
        self.gateway_id = gateway_id
        # The performance level of the ESSD. This parameter is required when CacheDiskCategory is set to cloud_essd. Valid values:
        # - PL1
        # - PL2
        # - PL3
        self.performance_level = performance_level
        self.security_token = security_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cache_disk_category is not None:
            result['CacheDiskCategory'] = self.cache_disk_category

        if self.cache_disk_size_in_gb is not None:
            result['CacheDiskSizeInGB'] = self.cache_disk_size_in_gb

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CacheDiskCategory') is not None:
            self.cache_disk_category = m.get('CacheDiskCategory')

        if m.get('CacheDiskSizeInGB') is not None:
            self.cache_disk_size_in_gb = m.get('CacheDiskSizeInGB')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        return self

