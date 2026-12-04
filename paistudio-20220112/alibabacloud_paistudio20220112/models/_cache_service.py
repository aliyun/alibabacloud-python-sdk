# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_paistudio20220112 import models as main_models
from darabonba.model import DaraModel

class CacheService(DaraModel):
    def __init__(
        self,
        cache_infos: List[main_models.CacheInfo] = None,
        cache_service_id: str = None,
        cluster_id: str = None,
        created_by: str = None,
        gmt_created: str = None,
        is_sharded: bool = None,
        network_type: str = None,
        quota_id: str = None,
        settings: main_models.CacheServiceSettings = None,
        status: str = None,
        support_rdma: bool = None,
        supported_client_quota_ids: List[str] = None,
        tenant_id: str = None,
        user_id: str = None,
        user_vpc: main_models.UserVpc = None,
    ):
        # The list of cache information for data sources connected to the cache service. Each element corresponds to a data source and its access port.
        self.cache_infos = cache_infos
        # The ID of the cache service, which uniquely identifies the cache service.
        self.cache_service_id = cache_service_id
        # The ID of the cluster where the cache service is deployed.
        self.cluster_id = cluster_id
        # The ID of the resource quota that created the cache service.
        self.created_by = created_by
        # The creation time of the cache service, in UTC and ISO 8601 format.
        self.gmt_created = gmt_created
        # Indicates whether the service discovery of the cache service is in shard mode.
        self.is_sharded = is_sharded
        # The type of RDMA network interface controller (NIC) used by the cache service. This parameter is returned only when SupportRDMA is true. Valid values: eic for EIC NIC, and mlx for Mellanox NIC. If RDMA is disabled, this parameter is empty.
        self.network_type = network_type
        # The ID of the resource quota to which the cache service belongs.
        self.quota_id = quota_id
        # The cache service configuration.
        self.settings = settings
        # The current status of the cache service.
        self.status = status
        # Indicates whether the cache service supports access over an RDMA network.
        self.support_rdma = support_rdma
        # The list of client quota IDs that are allowed to access the cache service.
        self.supported_client_quota_ids = supported_client_quota_ids
        # The ID of the tenant to which the cache service belongs, which is the Alibaba Cloud account ID.
        self.tenant_id = tenant_id
        # The ID of the user who created the cache service.
        self.user_id = user_id
        # The user VPC network information where the cache service is deployed, including configurations such as the VPC, vSwitch, and security group.
        self.user_vpc = user_vpc

    def validate(self):
        if self.cache_infos:
            for v1 in self.cache_infos:
                 if v1:
                    v1.validate()
        if self.settings:
            self.settings.validate()
        if self.user_vpc:
            self.user_vpc.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CacheInfos'] = []
        if self.cache_infos is not None:
            for k1 in self.cache_infos:
                result['CacheInfos'].append(k1.to_map() if k1 else None)

        if self.cache_service_id is not None:
            result['CacheServiceId'] = self.cache_service_id

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.created_by is not None:
            result['CreatedBy'] = self.created_by

        if self.gmt_created is not None:
            result['GmtCreated'] = self.gmt_created

        if self.is_sharded is not None:
            result['IsSharded'] = self.is_sharded

        if self.network_type is not None:
            result['NetworkType'] = self.network_type

        if self.quota_id is not None:
            result['QuotaId'] = self.quota_id

        if self.settings is not None:
            result['Settings'] = self.settings.to_map()

        if self.status is not None:
            result['Status'] = self.status

        if self.support_rdma is not None:
            result['SupportRDMA'] = self.support_rdma

        if self.supported_client_quota_ids is not None:
            result['SupportedClientQuotaIds'] = self.supported_client_quota_ids

        if self.tenant_id is not None:
            result['TenantId'] = self.tenant_id

        if self.user_id is not None:
            result['UserId'] = self.user_id

        if self.user_vpc is not None:
            result['UserVpc'] = self.user_vpc.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cache_infos = []
        if m.get('CacheInfos') is not None:
            for k1 in m.get('CacheInfos'):
                temp_model = main_models.CacheInfo()
                self.cache_infos.append(temp_model.from_map(k1))

        if m.get('CacheServiceId') is not None:
            self.cache_service_id = m.get('CacheServiceId')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('CreatedBy') is not None:
            self.created_by = m.get('CreatedBy')

        if m.get('GmtCreated') is not None:
            self.gmt_created = m.get('GmtCreated')

        if m.get('IsSharded') is not None:
            self.is_sharded = m.get('IsSharded')

        if m.get('NetworkType') is not None:
            self.network_type = m.get('NetworkType')

        if m.get('QuotaId') is not None:
            self.quota_id = m.get('QuotaId')

        if m.get('Settings') is not None:
            temp_model = main_models.CacheServiceSettings()
            self.settings = temp_model.from_map(m.get('Settings'))

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SupportRDMA') is not None:
            self.support_rdma = m.get('SupportRDMA')

        if m.get('SupportedClientQuotaIds') is not None:
            self.supported_client_quota_ids = m.get('SupportedClientQuotaIds')

        if m.get('TenantId') is not None:
            self.tenant_id = m.get('TenantId')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        if m.get('UserVpc') is not None:
            temp_model = main_models.UserVpc()
            self.user_vpc = temp_model.from_map(m.get('UserVpc'))

        return self

class CacheServiceSettings(DaraModel):
    def __init__(
        self,
        support_metadata_cache: bool = None,
    ):
        # Specifies whether the distributed metadata cache is enabled. Default value: false.
        self.support_metadata_cache = support_metadata_cache

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.support_metadata_cache is not None:
            result['SupportMetadataCache'] = self.support_metadata_cache

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SupportMetadataCache') is not None:
            self.support_metadata_cache = m.get('SupportMetadataCache')

        return self

