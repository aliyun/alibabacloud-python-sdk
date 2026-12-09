# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeDrSitePairsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        site_pairs: main_models.DescribeDrSitePairsResponseBodySitePairs = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The return code. A value of 200 indicates success. A value of a numeric string indicates the corresponding error code for a failure.
        self.code = code
        # The return message. A value of successful indicates success. A failure returns an error description.
        self.message = message
        # The current page number for a paging query. Default value: 1.
        self.page_number = page_number
        # The number of entries per page for a paging query. Default value: 10.
        self.page_size = page_size
        # The request ID. The ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # The list of site pairs.
        self.site_pairs = site_pairs
        # Indicates whether the call is successful. If the value is false, the gateway maps the error to an API error based on the Code and Message parameters.
        self.success = success
        # The total number of records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.site_pairs:
            self.site_pairs.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.site_pairs is not None:
            result['SitePairs'] = self.site_pairs.to_map()

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SitePairs') is not None:
            temp_model = main_models.DescribeDrSitePairsResponseBodySitePairs()
            self.site_pairs = temp_model.from_map(m.get('SitePairs'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeDrSitePairsResponseBodySitePairs(DaraModel):
    def __init__(
        self,
        site_pair: List[main_models.DescribeDrSitePairsResponseBodySitePairsSitePair] = None,
    ):
        # The list of site pairs.
        self.site_pair = site_pair

    def validate(self):
        if self.site_pair:
            for v1 in self.site_pair:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['SitePair'] = []
        if self.site_pair is not None:
            for k1 in self.site_pair:
                result['SitePair'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.site_pair = []
        if m.get('SitePair') is not None:
            for k1 in m.get('SitePair'):
                temp_model = main_models.DescribeDrSitePairsResponseBodySitePairsSitePair()
                self.site_pair.append(temp_model.from_map(k1))

        return self

class DescribeDrSitePairsResponseBodySitePairsSitePair(DaraModel):
    def __init__(
        self,
        allow_actions: List[str] = None,
        create_time: str = None,
        created_time: int = None,
        organization_id: str = None,
        primary_cloud_id: str = None,
        primary_region_id: str = None,
        primary_site_info: main_models.DescribeDrSitePairsResponseBodySitePairsSitePairPrimarySiteInfo = None,
        primary_site_name: str = None,
        primary_site_type: str = None,
        primary_vpc_id: str = None,
        replication_type: str = None,
        resource_group_id: str = None,
        secondary_cloud_id: str = None,
        secondary_region_id: str = None,
        secondary_site_info: main_models.DescribeDrSitePairsResponseBodySitePairsSitePairSecondarySiteInfo = None,
        secondary_site_name: str = None,
        secondary_site_type: str = None,
        secondary_vpc_id: str = None,
        server_count: int = None,
        site_pair_id: str = None,
        site_pair_type: str = None,
        statistics: main_models.DescribeDrSitePairsResponseBodySitePairsSitePairStatistics = None,
        upgrade_status: str = None,
        version: str = None,
    ):
        # The list of operations that can be performed on the site pair. CreateProtectionGroup is returned only when the site pair has zone mapping, vSwitch mapping, and security group mapping. Otherwise, an empty array is returned.
        self.allow_actions = allow_actions
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The creation timestamp in seconds. The value is a 10-digit UNIX timestamp in UTC.
        self.created_time = created_time
        # The organization ID.
        self.organization_id = organization_id
        # The ID of the production cloud.
        self.primary_cloud_id = primary_cloud_id
        # The region of the production site.
        self.primary_region_id = primary_region_id
        # The brief statistics of the production site. The current site pair list query operation returns a null object.
        self.primary_site_info = primary_site_info
        # The name of the production site.
        self.primary_site_name = primary_site_name
        # The type of the production site.
        self.primary_site_type = primary_site_type
        # The VPC ID of the production site.
        self.primary_vpc_id = primary_vpc_id
        # The replication technology type. Valid values:
        # - hdr_ebs: Asynchronous cloud disk replication disaster recovery.
        # - hdr_cdp: Continuous replication disaster recovery.
        self.replication_type = replication_type
        # The ID of the resource group to which the site pair belongs.
        self.resource_group_id = resource_group_id
        # The ID of the disaster recovery cloud.
        self.secondary_cloud_id = secondary_cloud_id
        # The region of the disaster recovery site.
        self.secondary_region_id = secondary_region_id
        # The brief statistics of the disaster recovery site. The current site pair list query operation returns a null object.
        self.secondary_site_info = secondary_site_info
        # The name of the disaster recovery site.
        self.secondary_site_name = secondary_site_name
        # The type of the disaster recovery site.
        self.secondary_site_type = secondary_site_type
        # The VPC ID of the disaster recovery site.
        self.secondary_vpc_id = secondary_vpc_id
        # **[Deprecated]** The number of protected instances under the site pair.
        self.server_count = server_count
        # The ID of the site pair.
        self.site_pair_id = site_pair_id
        # The disaster recovery type. Valid values:
        # - zone2zone: Cross-zone disaster recovery.
        # - cloud2cloud: Cross-region disaster recovery.
        # - cross2cloud: Cross-cloud disaster recovery.
        # - onpremise2cloud: On-premises to Alibaba Cloud.
        self.site_pair_type = site_pair_type
        # The brief statistics of the site pair.
        self.statistics = statistics
        # The upgrade status of the site pair. Valid values:
        # - NonUpgradeable: Not upgradeable.
        # - Upgradeable: Upgradeable.
        # - UpgradeError: Upgrade error.
        # - WaitForRestart: Waiting for restart.
        self.upgrade_status = upgrade_status
        # The version of the site pair. The version increments when the site pair is modified.
        self.version = version

    def validate(self):
        if self.primary_site_info:
            self.primary_site_info.validate()
        if self.secondary_site_info:
            self.secondary_site_info.validate()
        if self.statistics:
            self.statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_actions is not None:
            result['AllowActions'] = self.allow_actions

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.organization_id is not None:
            result['OrganizationId'] = self.organization_id

        if self.primary_cloud_id is not None:
            result['PrimaryCloudId'] = self.primary_cloud_id

        if self.primary_region_id is not None:
            result['PrimaryRegionId'] = self.primary_region_id

        if self.primary_site_info is not None:
            result['PrimarySiteInfo'] = self.primary_site_info.to_map()

        if self.primary_site_name is not None:
            result['PrimarySiteName'] = self.primary_site_name

        if self.primary_site_type is not None:
            result['PrimarySiteType'] = self.primary_site_type

        if self.primary_vpc_id is not None:
            result['PrimaryVpcId'] = self.primary_vpc_id

        if self.replication_type is not None:
            result['ReplicationType'] = self.replication_type

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.secondary_cloud_id is not None:
            result['SecondaryCloudId'] = self.secondary_cloud_id

        if self.secondary_region_id is not None:
            result['SecondaryRegionId'] = self.secondary_region_id

        if self.secondary_site_info is not None:
            result['SecondarySiteInfo'] = self.secondary_site_info.to_map()

        if self.secondary_site_name is not None:
            result['SecondarySiteName'] = self.secondary_site_name

        if self.secondary_site_type is not None:
            result['SecondarySiteType'] = self.secondary_site_type

        if self.secondary_vpc_id is not None:
            result['SecondaryVpcId'] = self.secondary_vpc_id

        if self.server_count is not None:
            result['ServerCount'] = self.server_count

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.site_pair_type is not None:
            result['SitePairType'] = self.site_pair_type

        if self.statistics is not None:
            result['Statistics'] = self.statistics.to_map()

        if self.upgrade_status is not None:
            result['UpgradeStatus'] = self.upgrade_status

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowActions') is not None:
            self.allow_actions = m.get('AllowActions')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('OrganizationId') is not None:
            self.organization_id = m.get('OrganizationId')

        if m.get('PrimaryCloudId') is not None:
            self.primary_cloud_id = m.get('PrimaryCloudId')

        if m.get('PrimaryRegionId') is not None:
            self.primary_region_id = m.get('PrimaryRegionId')

        if m.get('PrimarySiteInfo') is not None:
            temp_model = main_models.DescribeDrSitePairsResponseBodySitePairsSitePairPrimarySiteInfo()
            self.primary_site_info = temp_model.from_map(m.get('PrimarySiteInfo'))

        if m.get('PrimarySiteName') is not None:
            self.primary_site_name = m.get('PrimarySiteName')

        if m.get('PrimarySiteType') is not None:
            self.primary_site_type = m.get('PrimarySiteType')

        if m.get('PrimaryVpcId') is not None:
            self.primary_vpc_id = m.get('PrimaryVpcId')

        if m.get('ReplicationType') is not None:
            self.replication_type = m.get('ReplicationType')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('SecondaryCloudId') is not None:
            self.secondary_cloud_id = m.get('SecondaryCloudId')

        if m.get('SecondaryRegionId') is not None:
            self.secondary_region_id = m.get('SecondaryRegionId')

        if m.get('SecondarySiteInfo') is not None:
            temp_model = main_models.DescribeDrSitePairsResponseBodySitePairsSitePairSecondarySiteInfo()
            self.secondary_site_info = temp_model.from_map(m.get('SecondarySiteInfo'))

        if m.get('SecondarySiteName') is not None:
            self.secondary_site_name = m.get('SecondarySiteName')

        if m.get('SecondarySiteType') is not None:
            self.secondary_site_type = m.get('SecondarySiteType')

        if m.get('SecondaryVpcId') is not None:
            self.secondary_vpc_id = m.get('SecondaryVpcId')

        if m.get('ServerCount') is not None:
            self.server_count = m.get('ServerCount')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SitePairType') is not None:
            self.site_pair_type = m.get('SitePairType')

        if m.get('Statistics') is not None:
            temp_model = main_models.DescribeDrSitePairsResponseBodySitePairsSitePairStatistics()
            self.statistics = temp_model.from_map(m.get('Statistics'))

        if m.get('UpgradeStatus') is not None:
            self.upgrade_status = m.get('UpgradeStatus')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class DescribeDrSitePairsResponseBodySitePairsSitePairStatistics(DaraModel):
    def __init__(
        self,
        disk_count_of_protected_servers: int = None,
        disk_count_of_unprotected_servers: int = None,
        disk_size_of_protected_servers: int = None,
        disk_size_of_shadow_servers: int = None,
        disk_size_of_unprotected_servers: int = None,
        number_of_protected_servers: int = None,
        number_of_protection_groups: int = None,
        number_of_recovery_points: int = None,
        number_of_shadow_servers: int = None,
        number_of_un_protected_servers: int = None,
    ):
        # The number of disks of protected instances under the site pair. The current site pair list query operation does not return this statistical field.
        self.disk_count_of_protected_servers = disk_count_of_protected_servers
        # The number of disks of unprotected instances under the site pair. The current site pair list query operation does not return this statistical field.
        self.disk_count_of_unprotected_servers = disk_count_of_unprotected_servers
        # The total disk capacity of protected instances in bytes. The current site pair list query operation does not return this statistical field.
        self.disk_size_of_protected_servers = disk_size_of_protected_servers
        # The total disk capacity of shadow ECS instances for protected instances in bytes. This field is returned only in continuous replication disaster recovery scenarios.
        self.disk_size_of_shadow_servers = disk_size_of_shadow_servers
        # The total disk capacity of unprotected instances under the site pair in bytes. The current site pair list query operation does not return this statistical field.
        self.disk_size_of_unprotected_servers = disk_size_of_unprotected_servers
        # The number of protected instances under the site pair.
        self.number_of_protected_servers = number_of_protected_servers
        # The number of protection groups under the site pair. A single site pair supports up to 512 protection groups. The current site pair list query operation does not return this statistical field.
        self.number_of_protection_groups = number_of_protection_groups
        # The number of recovery points.
        self.number_of_recovery_points = number_of_recovery_points
        # The number of shadow ECS instances for protected instances. This field is returned only in continuous replication disaster recovery scenarios.
        self.number_of_shadow_servers = number_of_shadow_servers
        # The number of unprotected instances under the site pair. Only ECS instances added to the site pair are counted.
        self.number_of_un_protected_servers = number_of_un_protected_servers

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_count_of_protected_servers is not None:
            result['DiskCountOfProtectedServers'] = self.disk_count_of_protected_servers

        if self.disk_count_of_unprotected_servers is not None:
            result['DiskCountOfUnprotectedServers'] = self.disk_count_of_unprotected_servers

        if self.disk_size_of_protected_servers is not None:
            result['DiskSizeOfProtectedServers'] = self.disk_size_of_protected_servers

        if self.disk_size_of_shadow_servers is not None:
            result['DiskSizeOfShadowServers'] = self.disk_size_of_shadow_servers

        if self.disk_size_of_unprotected_servers is not None:
            result['DiskSizeOfUnprotectedServers'] = self.disk_size_of_unprotected_servers

        if self.number_of_protected_servers is not None:
            result['NumberOfProtectedServers'] = self.number_of_protected_servers

        if self.number_of_protection_groups is not None:
            result['NumberOfProtectionGroups'] = self.number_of_protection_groups

        if self.number_of_recovery_points is not None:
            result['NumberOfRecoveryPoints'] = self.number_of_recovery_points

        if self.number_of_shadow_servers is not None:
            result['NumberOfShadowServers'] = self.number_of_shadow_servers

        if self.number_of_un_protected_servers is not None:
            result['NumberOfUnProtectedServers'] = self.number_of_un_protected_servers

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskCountOfProtectedServers') is not None:
            self.disk_count_of_protected_servers = m.get('DiskCountOfProtectedServers')

        if m.get('DiskCountOfUnprotectedServers') is not None:
            self.disk_count_of_unprotected_servers = m.get('DiskCountOfUnprotectedServers')

        if m.get('DiskSizeOfProtectedServers') is not None:
            self.disk_size_of_protected_servers = m.get('DiskSizeOfProtectedServers')

        if m.get('DiskSizeOfShadowServers') is not None:
            self.disk_size_of_shadow_servers = m.get('DiskSizeOfShadowServers')

        if m.get('DiskSizeOfUnprotectedServers') is not None:
            self.disk_size_of_unprotected_servers = m.get('DiskSizeOfUnprotectedServers')

        if m.get('NumberOfProtectedServers') is not None:
            self.number_of_protected_servers = m.get('NumberOfProtectedServers')

        if m.get('NumberOfProtectionGroups') is not None:
            self.number_of_protection_groups = m.get('NumberOfProtectionGroups')

        if m.get('NumberOfRecoveryPoints') is not None:
            self.number_of_recovery_points = m.get('NumberOfRecoveryPoints')

        if m.get('NumberOfShadowServers') is not None:
            self.number_of_shadow_servers = m.get('NumberOfShadowServers')

        if m.get('NumberOfUnProtectedServers') is not None:
            self.number_of_un_protected_servers = m.get('NumberOfUnProtectedServers')

        return self

class DescribeDrSitePairsResponseBodySitePairsSitePairSecondarySiteInfo(DaraModel):
    def __init__(
        self,
        disk_size_of_protected_servers: int = None,
        disk_size_of_shadow_servers: int = None,
        number_of_protected_servers: int = None,
        number_of_recovery_points: int = None,
        number_of_shadow_servers: int = None,
        number_of_un_protected_servers: int = None,
        user_security_group_id: str = None,
        zone_id: str = None,
    ):
        # The total disk capacity of protected instances in bytes. The current site pair list query operation does not return this statistical field.
        self.disk_size_of_protected_servers = disk_size_of_protected_servers
        # The total disk capacity of shadow ECS instances for protected instances in bytes. This field is returned only in continuous replication disaster recovery scenarios.
        self.disk_size_of_shadow_servers = disk_size_of_shadow_servers
        # The number of protected instances under the site pair.
        self.number_of_protected_servers = number_of_protected_servers
        # The number of recovery points.
        self.number_of_recovery_points = number_of_recovery_points
        # The number of shadow ECS instances for protected instances. This field is returned only in continuous replication disaster recovery scenarios.
        self.number_of_shadow_servers = number_of_shadow_servers
        # The number of unprotected instances under the site pair. Only ECS instances added to the site pair are counted.
        self.number_of_un_protected_servers = number_of_un_protected_servers
        # The security group ID.
        self.user_security_group_id = user_security_group_id
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_size_of_protected_servers is not None:
            result['DiskSizeOfProtectedServers'] = self.disk_size_of_protected_servers

        if self.disk_size_of_shadow_servers is not None:
            result['DiskSizeOfShadowServers'] = self.disk_size_of_shadow_servers

        if self.number_of_protected_servers is not None:
            result['NumberOfProtectedServers'] = self.number_of_protected_servers

        if self.number_of_recovery_points is not None:
            result['NumberOfRecoveryPoints'] = self.number_of_recovery_points

        if self.number_of_shadow_servers is not None:
            result['NumberOfShadowServers'] = self.number_of_shadow_servers

        if self.number_of_un_protected_servers is not None:
            result['NumberOfUnProtectedServers'] = self.number_of_un_protected_servers

        if self.user_security_group_id is not None:
            result['UserSecurityGroupId'] = self.user_security_group_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskSizeOfProtectedServers') is not None:
            self.disk_size_of_protected_servers = m.get('DiskSizeOfProtectedServers')

        if m.get('DiskSizeOfShadowServers') is not None:
            self.disk_size_of_shadow_servers = m.get('DiskSizeOfShadowServers')

        if m.get('NumberOfProtectedServers') is not None:
            self.number_of_protected_servers = m.get('NumberOfProtectedServers')

        if m.get('NumberOfRecoveryPoints') is not None:
            self.number_of_recovery_points = m.get('NumberOfRecoveryPoints')

        if m.get('NumberOfShadowServers') is not None:
            self.number_of_shadow_servers = m.get('NumberOfShadowServers')

        if m.get('NumberOfUnProtectedServers') is not None:
            self.number_of_un_protected_servers = m.get('NumberOfUnProtectedServers')

        if m.get('UserSecurityGroupId') is not None:
            self.user_security_group_id = m.get('UserSecurityGroupId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

class DescribeDrSitePairsResponseBodySitePairsSitePairPrimarySiteInfo(DaraModel):
    def __init__(
        self,
        disk_size_of_protected_servers: int = None,
        disk_size_of_shadow_servers: int = None,
        number_of_protected_servers: int = None,
        number_of_recovery_points: int = None,
        number_of_shadow_servers: int = None,
        number_of_un_protected_servers: int = None,
        user_security_group_id: str = None,
        zone_id: str = None,
    ):
        # The total disk capacity of protected instances in bytes. The current site pair list query operation does not return this statistical field.
        self.disk_size_of_protected_servers = disk_size_of_protected_servers
        # The total disk capacity of shadow ECS instances for protected instances in bytes. This field is returned only in continuous replication disaster recovery scenarios.
        self.disk_size_of_shadow_servers = disk_size_of_shadow_servers
        # The number of protected instances under the site pair.
        self.number_of_protected_servers = number_of_protected_servers
        # The number of recovery points.
        self.number_of_recovery_points = number_of_recovery_points
        # The number of shadow ECS instances for protected instances. This field is returned only in continuous replication disaster recovery scenarios.
        self.number_of_shadow_servers = number_of_shadow_servers
        # The number of unprotected instances under the site pair. Only ECS instances added to the site pair are counted.
        self.number_of_un_protected_servers = number_of_un_protected_servers
        # The security group ID.
        self.user_security_group_id = user_security_group_id
        # The zone ID.
        self.zone_id = zone_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_size_of_protected_servers is not None:
            result['DiskSizeOfProtectedServers'] = self.disk_size_of_protected_servers

        if self.disk_size_of_shadow_servers is not None:
            result['DiskSizeOfShadowServers'] = self.disk_size_of_shadow_servers

        if self.number_of_protected_servers is not None:
            result['NumberOfProtectedServers'] = self.number_of_protected_servers

        if self.number_of_recovery_points is not None:
            result['NumberOfRecoveryPoints'] = self.number_of_recovery_points

        if self.number_of_shadow_servers is not None:
            result['NumberOfShadowServers'] = self.number_of_shadow_servers

        if self.number_of_un_protected_servers is not None:
            result['NumberOfUnProtectedServers'] = self.number_of_un_protected_servers

        if self.user_security_group_id is not None:
            result['UserSecurityGroupId'] = self.user_security_group_id

        if self.zone_id is not None:
            result['ZoneId'] = self.zone_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskSizeOfProtectedServers') is not None:
            self.disk_size_of_protected_servers = m.get('DiskSizeOfProtectedServers')

        if m.get('DiskSizeOfShadowServers') is not None:
            self.disk_size_of_shadow_servers = m.get('DiskSizeOfShadowServers')

        if m.get('NumberOfProtectedServers') is not None:
            self.number_of_protected_servers = m.get('NumberOfProtectedServers')

        if m.get('NumberOfRecoveryPoints') is not None:
            self.number_of_recovery_points = m.get('NumberOfRecoveryPoints')

        if m.get('NumberOfShadowServers') is not None:
            self.number_of_shadow_servers = m.get('NumberOfShadowServers')

        if m.get('NumberOfUnProtectedServers') is not None:
            self.number_of_un_protected_servers = m.get('NumberOfUnProtectedServers')

        if m.get('UserSecurityGroupId') is not None:
            self.user_security_group_id = m.get('UserSecurityGroupId')

        if m.get('ZoneId') is not None:
            self.zone_id = m.get('ZoneId')

        return self

