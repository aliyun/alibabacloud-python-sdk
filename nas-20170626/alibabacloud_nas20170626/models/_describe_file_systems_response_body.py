# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nas20170626 import models as main_models
from darabonba.model import DaraModel

class DescribeFileSystemsResponseBody(DaraModel):
    def __init__(
        self,
        file_systems: main_models.DescribeFileSystemsResponseBodyFileSystems = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        self.file_systems = file_systems
        # The page number of the file system list.
        self.page_number = page_number
        # The number of file systems per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of file systems.
        self.total_count = total_count

    def validate(self):
        if self.file_systems:
            self.file_systems.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.file_systems is not None:
            result['FileSystems'] = self.file_systems.to_map()

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FileSystems') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystems()
            self.file_systems = temp_model.from_map(m.get('FileSystems'))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeFileSystemsResponseBodyFileSystems(DaraModel):
    def __init__(
        self,
        file_system: List[main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystem] = None,
    ):
        self.file_system = file_system

    def validate(self):
        if self.file_system:
            for v1 in self.file_system:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['FileSystem'] = []
        if self.file_system is not None:
            for k1 in self.file_system:
                result['FileSystem'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.file_system = []
        if m.get('FileSystem') is not None:
            for k1 in m.get('FileSystem'):
                temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystem()
                self.file_system.append(temp_model.from_map(k1))

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystem(DaraModel):
    def __init__(
        self,
        access_point_count: str = None,
        auto_snapshot_policy_id: str = None,
        auto_upgrade_config: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemAutoUpgradeConfig = None,
        bandwidth: int = None,
        capacity: int = None,
        charge_type: str = None,
        create_time: str = None,
        description: str = None,
        encrypt_type: int = None,
        expired_time: str = None,
        file_system_id: str = None,
        file_system_type: str = None,
        kmskey_id: str = None,
        ldap: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemLdap = None,
        metered_archive_size: int = None,
        metered_iasize: int = None,
        metered_size: int = None,
        mount_targets: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargets = None,
        options: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemOptions = None,
        packages: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemPackages = None,
        protocol_type: str = None,
        quorum_vsw_id: str = None,
        read_cache: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemReadCache = None,
        redundancy_type: str = None,
        redundancy_vswitch_ids: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemRedundancyVSwitchIds = None,
        region_id: str = None,
        resource_group_id: str = None,
        status: str = None,
        storage_type: str = None,
        supported_features: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemSupportedFeatures = None,
        tags: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemTags = None,
        version: str = None,
        vpc_id: str = None,
        vsc_target: str = None,
        vsw_ids: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemVswIds = None,
        zone_id: str = None,
    ):
        self.access_point_count = access_point_count
        self.auto_snapshot_policy_id = auto_snapshot_policy_id
        self.auto_upgrade_config = auto_upgrade_config
        self.bandwidth = bandwidth
        self.capacity = capacity
        self.charge_type = charge_type
        self.create_time = create_time
        self.description = description
        self.encrypt_type = encrypt_type
        self.expired_time = expired_time
        self.file_system_id = file_system_id
        self.file_system_type = file_system_type
        self.kmskey_id = kmskey_id
        self.ldap = ldap
        self.metered_archive_size = metered_archive_size
        self.metered_iasize = metered_iasize
        self.metered_size = metered_size
        self.mount_targets = mount_targets
        self.options = options
        self.packages = packages
        self.protocol_type = protocol_type
        self.quorum_vsw_id = quorum_vsw_id
        self.read_cache = read_cache
        self.redundancy_type = redundancy_type
        self.redundancy_vswitch_ids = redundancy_vswitch_ids
        self.region_id = region_id
        self.resource_group_id = resource_group_id
        self.status = status
        self.storage_type = storage_type
        self.supported_features = supported_features
        self.tags = tags
        self.version = version
        self.vpc_id = vpc_id
        self.vsc_target = vsc_target
        self.vsw_ids = vsw_ids
        self.zone_id = zone_id

    def validate(self):
        if self.auto_upgrade_config:
            self.auto_upgrade_config.validate()
        if self.ldap:
            self.ldap.validate()
        if self.mount_targets:
            self.mount_targets.validate()
        if self.options:
            self.options.validate()
        if self.packages:
            self.packages.validate()
        if self.read_cache:
            self.read_cache.validate()
        if self.redundancy_vswitch_ids:
            self.redundancy_vswitch_ids.validate()
        if self.supported_features:
            self.supported_features.validate()
        if self.tags:
            self.tags.validate()
        if self.vsw_ids:
            self.vsw_ids.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_count is not None:
            result['AccessPointCount'] = self.access_point_count

        if self.auto_snapshot_policy_id is not None:
            result['AutoSnapshotPolicyId'] = self.auto_snapshot_policy_id

        if self.auto_upgrade_config is not None:
            result['AutoUpgradeConfig'] = self.auto_upgrade_config.to_map()

        if self.bandwidth is not None:
            result['Bandwidth'] = self.bandwidth

        if self.capacity is not None:
            result['Capacity'] = self.capacity

        if self.charge_type is not None:
            result['ChargeType'] = self.charge_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.encrypt_type is not None:
            result['EncryptType'] = self.encrypt_type

        if self.expired_time is not None:
            result['ExpiredTime'] = self.expired_time

        if self.file_system_id is not None:
            result['FileSystemId'] = self.file_system_id

        if self.file_system_type is not None:
            result['FileSystemType'] = self.file_system_type

        if self.kmskey_id is not None:
            result['KMSKeyId'] = self.kmskey_id

        if self.ldap is not None:
            result['Ldap'] = self.ldap.to_map()

        if self.metered_archive_size is not None:
            result['MeteredArchiveSize'] = self.metered_archive_size

        if self.metered_iasize is not None:
            result['MeteredIASize'] = self.metered_iasize

        if self.metered_size is not None:
            result['MeteredSize'] = self.metered_size

        if self.mount_targets is not None:
            result['MountTargets'] = self.mount_targets.to_map()

        if self.options is not None:
            result['Options'] = self.options.to_map()

        if self.packages is not None:
            result['Packages'] = self.packages.to_map()

        if self.protocol_type is not None:
            result['ProtocolType'] = self.protocol_type

        if self.quorum_vsw_id is not None:
            result['QuorumVswId'] = self.quorum_vsw_id

        if self.read_cache is not None:
            result['ReadCache'] = self.read_cache.to_map()

        if self.redundancy_type is not None:
            result['RedundancyType'] = self.redundancy_type

        if self.redundancy_vswitch_ids is not None:
            result['RedundancyVSwitchIds'] = self.redundancy_vswitch_ids.to_map()

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.status is not None:
            result['Status'] = self.status

        if self.storage_type is not None:
            result['StorageType'] = self.storage_type

        if self.supported_features is not None:
            result['SupportedFeatures'] = self.supported_features.to_map()

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.version is not None:
            result['Version'] = self.version

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vsc_target is not None:
            result['VscTarget'] = self.vsc_target

        if self.vsw_ids is not None:
            result['VswIds'] = self.vsw_ids.to_map()

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessPointCount') is not None:
            self.access_point_count = m.get('AccessPointCount')

        if m.get('AutoSnapshotPolicyId') is not None:
            self.auto_snapshot_policy_id = m.get('AutoSnapshotPolicyId')

        if m.get('AutoUpgradeConfig') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemAutoUpgradeConfig()
            self.auto_upgrade_config = temp_model.from_map(m.get('AutoUpgradeConfig'))

        if m.get('Bandwidth') is not None:
            self.bandwidth = m.get('Bandwidth')

        if m.get('Capacity') is not None:
            self.capacity = m.get('Capacity')

        if m.get('ChargeType') is not None:
            self.charge_type = m.get('ChargeType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EncryptType') is not None:
            self.encrypt_type = m.get('EncryptType')

        if m.get('ExpiredTime') is not None:
            self.expired_time = m.get('ExpiredTime')

        if m.get('FileSystemId') is not None:
            self.file_system_id = m.get('FileSystemId')

        if m.get('FileSystemType') is not None:
            self.file_system_type = m.get('FileSystemType')

        if m.get('KMSKeyId') is not None:
            self.kmskey_id = m.get('KMSKeyId')

        if m.get('Ldap') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemLdap()
            self.ldap = temp_model.from_map(m.get('Ldap'))

        if m.get('MeteredArchiveSize') is not None:
            self.metered_archive_size = m.get('MeteredArchiveSize')

        if m.get('MeteredIASize') is not None:
            self.metered_iasize = m.get('MeteredIASize')

        if m.get('MeteredSize') is not None:
            self.metered_size = m.get('MeteredSize')

        if m.get('MountTargets') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargets()
            self.mount_targets = temp_model.from_map(m.get('MountTargets'))

        if m.get('Options') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemOptions()
            self.options = temp_model.from_map(m.get('Options'))

        if m.get('Packages') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemPackages()
            self.packages = temp_model.from_map(m.get('Packages'))

        if m.get('ProtocolType') is not None:
            self.protocol_type = m.get('ProtocolType')

        if m.get('QuorumVswId') is not None:
            self.quorum_vsw_id = m.get('QuorumVswId')

        if m.get('ReadCache') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemReadCache()
            self.read_cache = temp_model.from_map(m.get('ReadCache'))

        if m.get('RedundancyType') is not None:
            self.redundancy_type = m.get('RedundancyType')

        if m.get('RedundancyVSwitchIds') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemRedundancyVSwitchIds()
            self.redundancy_vswitch_ids = temp_model.from_map(m.get('RedundancyVSwitchIds'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('StorageType') is not None:
            self.storage_type = m.get('StorageType')

        if m.get('SupportedFeatures') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemSupportedFeatures()
            self.supported_features = temp_model.from_map(m.get('SupportedFeatures'))

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('Version') is not None:
            self.version = m.get('Version')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VscTarget') is not None:
            self.vsc_target = m.get('VscTarget')

        if m.get('VswIds') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemVswIds()
            self.vsw_ids = temp_model.from_map(m.get('VswIds'))

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemVswIds(DaraModel):
    def __init__(
        self,
        vsw_id: List[str] = None,
    ):
        self.vsw_id = vsw_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.vsw_id is not None:
            result['VswId'] = self.vsw_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VswId') is not None:
            self.vsw_id = m.get('VswId')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemTagsTag] = None,
    ):
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemTagsTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemSupportedFeatures(DaraModel):
    def __init__(
        self,
        supported_feature: List[str] = None,
    ):
        self.supported_feature = supported_feature

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.supported_feature is not None:
            result['SupportedFeature'] = self.supported_feature

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SupportedFeature') is not None:
            self.supported_feature = m.get('SupportedFeature')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemRedundancyVSwitchIds(DaraModel):
    def __init__(
        self,
        redundancy_vswitch_id: List[str] = None,
    ):
        self.redundancy_vswitch_id = redundancy_vswitch_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.redundancy_vswitch_id is not None:
            result['RedundancyVSwitchId'] = self.redundancy_vswitch_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RedundancyVSwitchId') is not None:
            self.redundancy_vswitch_id = m.get('RedundancyVSwitchId')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemReadCache(DaraModel):
    def __init__(
        self,
        read_cache_capacity: int = None,
        status: str = None,
        update_time: str = None,
    ):
        self.read_cache_capacity = read_cache_capacity
        self.status = status
        self.update_time = update_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.read_cache_capacity is not None:
            result['ReadCacheCapacity'] = self.read_cache_capacity

        if self.status is not None:
            result['Status'] = self.status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ReadCacheCapacity') is not None:
            self.read_cache_capacity = m.get('ReadCacheCapacity')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemPackages(DaraModel):
    def __init__(
        self,
        package: List[main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemPackagesPackage] = None,
    ):
        self.package = package

    def validate(self):
        if self.package:
            for v1 in self.package:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Package'] = []
        if self.package is not None:
            for k1 in self.package:
                result['Package'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.package = []
        if m.get('Package') is not None:
            for k1 in m.get('Package'):
                temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemPackagesPackage()
                self.package.append(temp_model.from_map(k1))

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemPackagesPackage(DaraModel):
    def __init__(
        self,
        expired_time: str = None,
        package_id: str = None,
        package_type: str = None,
        size: int = None,
        start_time: str = None,
    ):
        self.expired_time = expired_time
        self.package_id = package_id
        self.package_type = package_type
        self.size = size
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.expired_time is not None:
            result['ExpiredTime'] = self.expired_time

        if self.package_id is not None:
            result['PackageId'] = self.package_id

        if self.package_type is not None:
            result['PackageType'] = self.package_type

        if self.size is not None:
            result['Size'] = self.size

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExpiredTime') is not None:
            self.expired_time = m.get('ExpiredTime')

        if m.get('PackageId') is not None:
            self.package_id = m.get('PackageId')

        if m.get('PackageType') is not None:
            self.package_type = m.get('PackageType')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemOptions(DaraModel):
    def __init__(
        self,
        enable_abe: bool = None,
        enable_data_insight: bool = None,
        enable_oplock: bool = None,
        vsc_access_point_access_only: bool = None,
    ):
        self.enable_abe = enable_abe
        self.enable_data_insight = enable_data_insight
        self.enable_oplock = enable_oplock
        self.vsc_access_point_access_only = vsc_access_point_access_only

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_abe is not None:
            result['EnableABE'] = self.enable_abe

        if self.enable_data_insight is not None:
            result['EnableDataInsight'] = self.enable_data_insight

        if self.enable_oplock is not None:
            result['EnableOplock'] = self.enable_oplock

        if self.vsc_access_point_access_only is not None:
            result['VscAccessPointAccessOnly'] = self.vsc_access_point_access_only

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableABE') is not None:
            self.enable_abe = m.get('EnableABE')

        if m.get('EnableDataInsight') is not None:
            self.enable_data_insight = m.get('EnableDataInsight')

        if m.get('EnableOplock') is not None:
            self.enable_oplock = m.get('EnableOplock')

        if m.get('VscAccessPointAccessOnly') is not None:
            self.vsc_access_point_access_only = m.get('VscAccessPointAccessOnly')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargets(DaraModel):
    def __init__(
        self,
        mount_target: List[main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTarget] = None,
    ):
        self.mount_target = mount_target

    def validate(self):
        if self.mount_target:
            for v1 in self.mount_target:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['MountTarget'] = []
        if self.mount_target is not None:
            for k1 in self.mount_target:
                result['MountTarget'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.mount_target = []
        if m.get('MountTarget') is not None:
            for k1 in m.get('MountTarget'):
                temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTarget()
                self.mount_target.append(temp_model.from_map(k1))

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTarget(DaraModel):
    def __init__(
        self,
        access_group_name: str = None,
        client_master_nodes: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetClientMasterNodes = None,
        dual_stack_mount_target_domain: str = None,
        mount_target_domain: str = None,
        network_type: str = None,
        status: str = None,
        tags: main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetTags = None,
        vpc_id: str = None,
        vsw_id: str = None,
    ):
        self.access_group_name = access_group_name
        self.client_master_nodes = client_master_nodes
        self.dual_stack_mount_target_domain = dual_stack_mount_target_domain
        self.mount_target_domain = mount_target_domain
        self.network_type = network_type
        self.status = status
        self.tags = tags
        self.vpc_id = vpc_id
        self.vsw_id = vsw_id

    def validate(self):
        if self.client_master_nodes:
            self.client_master_nodes.validate()
        if self.tags:
            self.tags.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_group_name is not None:
            result['AccessGroupName'] = self.access_group_name

        if self.client_master_nodes is not None:
            result['ClientMasterNodes'] = self.client_master_nodes.to_map()

        if self.dual_stack_mount_target_domain is not None:
            result['DualStackMountTargetDomain'] = self.dual_stack_mount_target_domain

        if self.mount_target_domain is not None:
            result['MountTargetDomain'] = self.mount_target_domain

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.status is not None:
            result['Status'] = self.status

        if self.tags is not None:
            result['Tags'] = self.tags.to_map()

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        if self.vsw_id is not None:
            result['VswId'] = self.vsw_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessGroupName') is not None:
            self.access_group_name = m.get('AccessGroupName')

        if m.get('ClientMasterNodes') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetClientMasterNodes()
            self.client_master_nodes = temp_model.from_map(m.get('ClientMasterNodes'))

        if m.get('DualStackMountTargetDomain') is not None:
            self.dual_stack_mount_target_domain = m.get('DualStackMountTargetDomain')

        if m.get('MountTargetDomain') is not None:
            self.mount_target_domain = m.get('MountTargetDomain')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Tags') is not None:
            temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetTags()
            self.tags = temp_model.from_map(m.get('Tags'))

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        if m.get('VswId') is not None:
            self.vsw_id = m.get('VswId')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetTags(DaraModel):
    def __init__(
        self,
        tag: List[main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetTagsTag] = None,
    ):
        self.tag = tag

    def validate(self):
        if self.tag:
            for v1 in self.tag:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Tag'] = []
        if self.tag is not None:
            for k1 in self.tag:
                result['Tag'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.tag = []
        if m.get('Tag') is not None:
            for k1 in m.get('Tag'):
                temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetTagsTag()
                self.tag.append(temp_model.from_map(k1))

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetTagsTag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        self.key = key
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetClientMasterNodes(DaraModel):
    def __init__(
        self,
        client_master_node: List[main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetClientMasterNodesClientMasterNode] = None,
    ):
        self.client_master_node = client_master_node

    def validate(self):
        if self.client_master_node:
            for v1 in self.client_master_node:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ClientMasterNode'] = []
        if self.client_master_node is not None:
            for k1 in self.client_master_node:
                result['ClientMasterNode'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.client_master_node = []
        if m.get('ClientMasterNode') is not None:
            for k1 in m.get('ClientMasterNode'):
                temp_model = main_models.DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetClientMasterNodesClientMasterNode()
                self.client_master_node.append(temp_model.from_map(k1))

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemMountTargetsMountTargetClientMasterNodesClientMasterNode(DaraModel):
    def __init__(
        self,
        default_passwd: str = None,
        ecs_id: str = None,
        ecs_ip: str = None,
    ):
        self.default_passwd = default_passwd
        self.ecs_id = ecs_id
        self.ecs_ip = ecs_ip

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_passwd is not None:
            result['DefaultPasswd'] = self.default_passwd

        if self.ecs_id is not None:
            result['EcsId'] = self.ecs_id

        if self.ecs_ip is not None:
            result['EcsIp'] = self.ecs_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultPasswd') is not None:
            self.default_passwd = m.get('DefaultPasswd')

        if m.get('EcsId') is not None:
            self.ecs_id = m.get('EcsId')

        if m.get('EcsIp') is not None:
            self.ecs_ip = m.get('EcsIp')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemLdap(DaraModel):
    def __init__(
        self,
        bind_dn: str = None,
        search_base: str = None,
        uri: str = None,
    ):
        self.bind_dn = bind_dn
        self.search_base = search_base
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bind_dn is not None:
            result['BindDN'] = self.bind_dn

        if self.search_base is not None:
            result['SearchBase'] = self.search_base

        if self.uri is not None:
            result['URI'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindDN') is not None:
            self.bind_dn = m.get('BindDN')

        if m.get('SearchBase') is not None:
            self.search_base = m.get('SearchBase')

        if m.get('URI') is not None:
            self.uri = m.get('URI')

        return self

class DescribeFileSystemsResponseBodyFileSystemsFileSystemAutoUpgradeConfig(DaraModel):
    def __init__(
        self,
        capacity_used_ratio: int = None,
        enabled: bool = None,
        step: int = None,
        time: int = None,
    ):
        self.capacity_used_ratio = capacity_used_ratio
        self.enabled = enabled
        self.step = step
        self.time = time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.capacity_used_ratio is not None:
            result['capacityUsedRatio'] = self.capacity_used_ratio

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.step is not None:
            result['step'] = self.step

        if self.time is not None:
            result['time'] = self.time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('capacityUsedRatio') is not None:
            self.capacity_used_ratio = m.get('capacityUsedRatio')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('step') is not None:
            self.step = m.get('step')

        if m.get('time') is not None:
            self.time = m.get('time')

        return self

