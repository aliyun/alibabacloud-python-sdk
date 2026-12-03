# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSpecificationsRequest(DaraModel):
    def __init__(
        self,
        file_system_type: str = None,
        protocol_type: str = None,
        region_id: str = None,
        storage_type: str = None,
        zone_id: str = None,
    ):
        # The file system type.
        # 
        # Valid values:
        # - standard: General-purpose NAS.
        # - extreme: Extreme NAS.
        # - cpfs: General-purpose CPFS.
        # - bmcpfs: CPFS for Lingjun.
        # 
        # This parameter is required.
        self.file_system_type = file_system_type
        # The protocol type. If you do not specify this parameter, all optional protocol types under the current FileSystemType and ZoneId are returned.
        self.protocol_type = protocol_type
        # The region ID. You can call the DescribeRegions operation to query the region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The storage type. If you do not specify this parameter, all optional storage types under the current FileSystemType and ZoneId are returned.
        self.storage_type = storage_type
        # The zone ID. You can call the DescribeZones operation to query the zone list. If you do not specify this parameter, the resource information of all zones in the current RegionId and FileSystemType is returned.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_system_type is not None:
            result['FileSystemType'] = self.file_system_type

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystemType') is not None:
            self.file_system_type = m.get('FileSystemType')

        if m.get('ProtocolType') is not None:
            self.protocol_type = m.get('ProtocolType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

