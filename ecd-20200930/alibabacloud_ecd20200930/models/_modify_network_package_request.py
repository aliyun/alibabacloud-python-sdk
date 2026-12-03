# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyNetworkPackageRequest(DaraModel):
    def __init__(
        self,
        bandwidth: int = None,
        network_package_id: str = None,
        region_id: str = None,
    ):
        # The peak public network bandwidth. Unit: Mbit/s.    
        # If the type is PayByTraffic, Internet bandwidth range is 10 to 200.
        # If the type is PayByBandwidth, Internet bandwidth range is 10 to 1000.
        self.bandwidth = bandwidth
        # The ID of the Internet access package.
        # 
        # This parameter is required.
        self.network_package_id = network_package_id
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.network_package_id is not None:
            result['NetworkPackageId'] = self.network_package_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('NetworkPackageId') is not None:
            self.network_package_id = m.get('NetworkPackageId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

