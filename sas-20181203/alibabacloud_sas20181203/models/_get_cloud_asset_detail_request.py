# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class GetCloudAssetDetailRequest(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        cloud_asset_instances: List[main_models.GetCloudAssetDetailRequestCloudAssetInstances] = None,
        resource_directory_account_id: int = None,
        vendor: int = None,
    ):
        # The subtype of the cloud asset.
        self.asset_sub_type = asset_sub_type
        # The type of the cloud asset. Valid values:
        # 
        # - **0**: Elastic Compute Service (ECS) server
        # - **1**: load balancing
        # - **3**: ApsaraDB RDS database
        # - **4**: ApsaraDB for MongoDB database
        # - **5**: Tair (Redis® OSS-Compatible) database
        # - **6**: Container Registry
        # - **8**: Container Service for Kubernetes (ACK)
        # - **9**: Virtual Private Cloud (VPC)
        # - **11**: ActionTrail
        # - **12**: Content Delivery Network (CDN)
        # - **13**: Certificate Management Service
        # - **14**: Yunxiao
        # - **15**: Resource Access Management (RAM)
        # - **16**: Anti-DDoS
        # - **17**: Web Application Firewall (WAF)
        # - **18**: Object Storage Service (OSS)
        # - **19**: PolarDB cloud-native relational database
        # - **20**: ApsaraDB RDS for PostgreSQL database
        # - **21**: Microservices DPI engine
        # - **22**: Apsara File Storage NAS
        # - **23**: Data Security Center (DSC)
        # - **24**: Elastic IP Address (EIP)
        # - **25**: Identity as a Service (IDaaS) EIAM
        # - **26**: PolarDB-X
        # - **27**: Elasticsearch
        self.asset_type = asset_type
        # The list of detailed asset information.
        self.cloud_asset_instances = cloud_asset_instances
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The vendor of the cloud asset. Valid values:
        # 
        # - **0**: Alibaba Cloud assets
        # - **1**: Non-cloud assets
        # - **2**: IDC assets
        # - **3**, **4**, **5**, and **7**: Other cloud assets
        # - **8**: Simple Application Server
        self.vendor = vendor

    def validate(self):
        if self.cloud_asset_instances:
            for v1 in self.cloud_asset_instances:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        result['CloudAssetInstances'] = []
        if self.cloud_asset_instances is not None:
            for k1 in self.cloud_asset_instances:
                result['CloudAssetInstances'].append(k1.to_map() if k1 else None)

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        self.cloud_asset_instances = []
        if m.get('CloudAssetInstances') is not None:
            for k1 in m.get('CloudAssetInstances'):
                temp_model = main_models.GetCloudAssetDetailRequestCloudAssetInstances()
                self.cloud_asset_instances.append(temp_model.from_map(k1))

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

class GetCloudAssetDetailRequestCloudAssetInstances(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        region_id: str = None,
    ):
        # The instance ID of the cloud asset.
        self.instance_id = instance_id
        # The region where the cloud asset is located.
        # > For the mappings between region IDs and region names, see [Regions and zones](https://help.aliyun.com/document_detail/40654.html).
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

