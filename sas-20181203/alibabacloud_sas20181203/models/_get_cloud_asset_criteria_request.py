# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class GetCloudAssetCriteriaRequest(DaraModel):
    def __init__(
        self,
        cloud_asset_types: List[main_models.GetCloudAssetCriteriaRequestCloudAssetTypes] = None,
        resource_directory_account_id: int = None,
        value: str = None,
    ):
        # The list of asset type information for cloud assets.
        self.cloud_asset_types = cloud_asset_types
        # The ID of the member account in the resource directory (Alibaba Cloud account).
        # > You can call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The fuzzy match value entered when querying cloud assets.
        self.value = value

    def validate(self):
        if self.cloud_asset_types:
            for v1 in self.cloud_asset_types:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CloudAssetTypes'] = []
        if self.cloud_asset_types is not None:
            for k1 in self.cloud_asset_types:
                result['CloudAssetTypes'].append(k1.to_map() if k1 else None)

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cloud_asset_types = []
        if m.get('CloudAssetTypes') is not None:
            for k1 in m.get('CloudAssetTypes'):
                temp_model = main_models.GetCloudAssetCriteriaRequestCloudAssetTypes()
                self.cloud_asset_types.append(temp_model.from_map(k1))

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

class GetCloudAssetCriteriaRequestCloudAssetTypes(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
    ):
        # The subtype of the cloud service. The asset type and subtype. Valid values:
        # 
        # - **0**: cloud server ECS 
        #     *  **1**: Disk (storage)
        #     *  **2**: Security group
        #     *  **100**: Instance
        # - **1**: Server Load Balancer
        #     *  **0**: Server Load Balancer
        #     *  **1**: Application Load Balancer
        # - **3**: ApsaraDB RDS
        #     *  **0**: Instance
        # - **4**: ApsaraDB for MongoDB
        #     *  **0**: Instance
        # - **5**: Tair (Redis® OSS-Compatible)
        #     *  **0**: Instance
        # - **6**: Container Registry
        #     *  **1**: Enterprise Edition
        #     *  **2**: Personal Edition
        # - **8**: Container Service for Kubernetes (ACK)
        #     *  **0**: Cluster
        # - **9**: Virtual Private Cloud (VPC)
        #     *  **0**: NAT gateway
        #     *  **1**: EIP
        #     *  **2**: VPN
        #     *  **3**: Flow log
        # - **11**: ActionTrail
        #     *  **0**: Trail
        # - **12**: Alibaba Cloud CDN
        #     *  **0**: Instance
        # - **13**: Certificate Management Service
        #     *  **0**: Certificate
        # - **14**: Apsara DevOps
        #     *  **0**: Organization
        # - **16**: Anti-DDoS
        #     *  **0**: Instance
        # - **17**: Web Application Firewall (WAF)
        #     *  **0**: Domain name
        # - **18**: Object Storage Service (OSS)
        #     *  **0**: Bucket
        # - **19**: PolarDB
        #     *  **0**: Cluster
        # - **20**: ApsaraDB for PostgreSQL
        #     *  **0**: Instance
        # - **21**: Microservices Engine
        #     *  **0**: Cluster
        # - **22**: File Storage NAS
        #     *  **0**: File system
        # - **23**: Data Security Center (DSC)
        #     *  **0**: Instance
        # - **24**: Elastic IP Address (EIP)
        #     *  **0**: Anycast EIP
        # - **25**: Identity as a Service (IDaaS) EIAM
        #     *  **0**: Instance
        # - **26**: PolarDB-X
        #     *  **0**: Instance
        # - **27**: Elasticsearch
        #     *  **0**: Instance
        self.asset_sub_type = asset_sub_type
        # The type of the asset. Valid values:
        # 
        # - **0**: cloud server ECS
        # - **1**: Server Load Balancer
        # - **3**: ApsaraDB RDS
        # - **4**: ApsaraDB for MongoDB
        # - **5**: Tair (Redis® OSS-Compatible)
        # - **6**: Container Registry
        # - **8**: Container Service for Kubernetes (ACK)
        # - **9**: Virtual Private Cloud (VPC)
        # - **11**: ActionTrail
        # - **12**: Alibaba Cloud CDN
        # - **13**: Certificate Management Service
        # - **14**: Apsara DevOps
        # - **16**: Anti-DDoS
        # - **17**: Web Application Firewall (WAF)
        # - **18**: Object Storage Service (OSS)
        # - **19**: PolarDB
        # - **20**: ApsaraDB for PostgreSQL
        # - **21**: Microservices Engine
        # - **22**: File Storage NAS
        # - **23**: Data Security Center (DSC)
        # - **24**: Elastic IP Address (EIP)
        # - **25**: Identity as a Service (IDaaS) EIAM
        # - **26**: PolarDB-X
        # - **27**: Elasticsearch
        self.asset_type = asset_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        return self

