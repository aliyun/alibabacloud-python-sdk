# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePriceRequest(DaraModel):
    def __init__(
        self,
        capacity: int = None,
        dry_run: bool = None,
        enable_lifecycle_rules: bool = None,
        enable_recycle_bin: bool = None,
        encrypt_type: int = None,
        file_system_type: str = None,
        hpn_zone: str = None,
        protocol_type: str = None,
        read_cache_capacity: int = None,
        region_id: str = None,
        storage_type: str = None,
        zone_id: str = None,
    ):
        # The capacity of the file system. Unit: GiB. The value must be a positive integer and meet the capacity constraints (minimum, maximum, and step size) of the corresponding StorageType.
        # 
        # The minimum capacity is 500 GiB for General-purpose NAS, 100 GiB for Extreme NAS, and 10240 GiB for General-purpose CPFS. For CPFS for Lingjun, the capacity tiers vary based on StorageType. You can call DescribeSpecifications to query the capacity tiers.
        # 
        # This parameter is required.
        self.capacity = capacity
        # Specifies whether to perform a trial calculation (lightweight price inquiry). Valid values:
        # - true: Trial calculation mode. Only the display price is returned as an estimated bill. Price.Order.OrderLines.ModuleInstance and Price.Rules are empty arrays. This mode is applicable to pure display scenarios such as calculators.
        # - false (default): Order price inquiry mode. The pricing result is completely consistent with the order placement process, and the billing module details and discount rules are returned.
        # 
        # Neither mode verifies inventory.
        self.dry_run = dry_run
        # Specifies whether to enable lifecycle management rules. Default value: false. This parameter is supported only for Capacity NAS.
        self.enable_lifecycle_rules = enable_lifecycle_rules
        # Specifies whether to enable the recycle bin feature. Default value: false.
        self.enable_recycle_bin = enable_recycle_bin
        # The encryption type of the file system. Valid values:
        # - 0 (default): Not encrypted.
        # - 1: NAS-managed key. Supported when FileSystemType is set to standard or extreme.
        # - 2: Custom Key (KMS). Supported when FileSystemType is set to standard or extreme.
        self.encrypt_type = encrypt_type
        # The file system type. Valid values:
        # - standard: General-purpose NAS.
        # - extreme: Extreme NAS.
        # - cpfs: General-purpose CPFS.
        # - bmcpfs: CPFS for Lingjun.
        # 
        # This parameter is required.
        self.file_system_type = file_system_type
        # The cluster ID (high-performance network zone). This parameter is required when FileSystemType is set to bmcpfs. You can call DescribeSpecifications to query the available values.
        self.hpn_zone = hpn_zone
        # The file transfer protocol type.
        # 
        # - If FileSystemType is set to standard, valid values are NFS and SMB.
        # - If FileSystemType is set to extreme, the valid value is NFS.
        # - If FileSystemType is set to cpfs or bmcpfs, the valid value is cpfs.
        # 
        # This parameter is required.
        self.protocol_type = protocol_type
        # The read cache capacity.
        self.read_cache_capacity = read_cache_capacity
        # The region ID.
        # 
        # You can call DescribeRegions to query the most recent region list.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The storage type. The valid values vary based on the file system type:
        # - If FileSystemType is set to standard, valid values are Performance, Capacity, Premium, and AgenticFS.
        # - If FileSystemType is set to extreme, valid values are Standard and Advanced.
        # - If FileSystemType is set to cpfs, valid values are Standard, Advanced, Economic, and different baseline specifications.
        # - If FileSystemType is set to bmcpfs, valid values are storage specifications for CPFS for Lingjun.
        # 
        # You can call DescribeSpecifications to query the available storage types for the current configurations.
        # 
        # This parameter is required.
        self.storage_type = storage_type
        # The zone ID.
        # 
        # You can call DescribeZones to query the zone list. If this parameter is not specified, the price is queried based on the RegionId dimension.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capacity is not None:
            result['Capacity'] = self.capacity

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.enable_lifecycle_rules is not None:
            result['EnableLifecycleRules'] = self.enable_lifecycle_rules

        if self.enable_recycle_bin is not None:
            result['EnableRecycleBin'] = self.enable_recycle_bin

        if self.encrypt_type is not None:
            result['EncryptType'] = self.encrypt_type

        if self.file_system_type is not None:
            result['FileSystemType'] = self.file_system_type

        if self.hpn_zone is not None:
            result['HpnZone'] = self.hpn_zone

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type

        if self.read_cache_capacity is not None:
            result['ReadCacheCapacity'] = self.read_cache_capacity

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Capacity') is not None:
            self.capacity = m.get('Capacity')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('EnableLifecycleRules') is not None:
            self.enable_lifecycle_rules = m.get('EnableLifecycleRules')

        if m.get('EnableRecycleBin') is not None:
            self.enable_recycle_bin = m.get('EnableRecycleBin')

        if m.get('EncryptType') is not None:
            self.encrypt_type = m.get('EncryptType')

        if m.get('FileSystemType') is not None:
            self.file_system_type = m.get('FileSystemType')

        if m.get('HpnZone') is not None:
            self.hpn_zone = m.get('HpnZone')

        if m.get('ProtocolType') is not None:
            self.protocol_type = m.get('ProtocolType')

        if m.get('ReadCacheCapacity') is not None:
            self.read_cache_capacity = m.get('ReadCacheCapacity')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

