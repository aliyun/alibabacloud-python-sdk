# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListCloudAssetSchemasRequest(DaraModel):
    def __init__(
        self,
        associated_data_only: bool = None,
        cloud_asset_types: List[main_models.ListCloudAssetSchemasRequestCloudAssetTypes] = None,
        current_page: int = None,
        data_names: List[str] = None,
        lang: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
    ):
        # Specifies whether to filter out the properties that can be associated with other assets.
        self.associated_data_only = associated_data_only
        # The list of asset type information for cloud assets.
        self.cloud_asset_types = cloud_asset_types
        # The page number of the current page in a paging query. Default value: **1**.
        self.current_page = current_page
        # The list of asset data names.
        self.data_names = data_names
        # The language of the request and response. Default value: **zh**. Valid values:
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The number of whitelist rules to return on each page in a paging query. Default value: **10**, which indicates that 10 whitelist rules are displayed on each page.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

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
        if self.associated_data_only is not None:
            result['AssociatedDataOnly'] = self.associated_data_only

        result['CloudAssetTypes'] = []
        if self.cloud_asset_types is not None:
            for k1 in self.cloud_asset_types:
                result['CloudAssetTypes'].append(k1.to_map() if k1 else None)

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.data_names is not None:
            result['DataNames'] = self.data_names

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssociatedDataOnly') is not None:
            self.associated_data_only = m.get('AssociatedDataOnly')

        self.cloud_asset_types = []
        if m.get('CloudAssetTypes') is not None:
            for k1 in m.get('CloudAssetTypes'):
                temp_model = main_models.ListCloudAssetSchemasRequestCloudAssetTypes()
                self.cloud_asset_types.append(temp_model.from_map(k1))

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('DataNames') is not None:
            self.data_names = m.get('DataNames')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

class ListCloudAssetSchemasRequestCloudAssetTypes(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        vendor: int = None,
    ):
        # The child class of the cloud service. Asset type-child class. Valid values:
        # 
        # - **0**: Elastic Compute Service (ECS) 
        #     *  **1**: Disk (storage)
        #     *  **2**: Security group
        #     *  **100**: Instance
        # - **1**: load balancing
        #     *  **0**: Server Load Balancer
        #     *  **1**: Application Load Balancer
        # - **3**: ApsaraDB RDS database
        #     *  **0**: Instance
        # - **4**: ApsaraDB for MongoDB database
        #     *  **0**: Instance
        # - **5**: Tair (Redis® OSS-Compatible) database
        #     *  **0**: Instance
        # - **6**: Container Registry
        #     *  **1**: Enterprise Edition
        #     *  **2**: Personal Edition
        # - **8**: Container Service for Kubernetes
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
        # - **14**: Yunxiao
        #     *  **0**: Organization
        # - **16**: Anti-DDoS
        #     *  **0**: Instance
        # - **17**: Web Application Firewall (WAF)
        #     *  **0**: Domain name
        # - **18**: Object Storage Service (OSS)
        #     *  **0**: Bucket
        # - **19**: PolarDB cloud-native relational database
        #     *  **0**: Cluster
        # - **20**: ApsaraDB RDS for PostgreSQL database
        #     *  **0**: Instance
        # - **21**: Microservices DPI engine
        #     *  **0**: Cluster
        # - **22**: File Storage NAS
        #     *  **0**: File system
        # - **23**: Data Security Center
        #     *  **0**: Instance
        # - **24**: Elastic IP Address
        #     *  **0**: Anycast EIP
        # - **25**: EIAM
        #     *  **0**: Instance
        # - **26**: PolarDB-X
        #     *  **0**: Instance
        # - **27**: Elasticsearch
        #     *  **0**: Instance
        self.asset_sub_type = asset_sub_type
        # The type of the asset. Valid values:
        # 
        # - **0**: Elastic Compute Service (ECS) server
        # - **1**: load balancing
        # - **3**: ApsaraDB RDS database
        # - **4**: ApsaraDB for MongoDB database
        # - **5**: Tair (Redis® OSS-Compatible) database
        # - **6**: Container Registry
        # - **8**: Container Service for Kubernetes
        # - **9**: Virtual Private Cloud (VPC)
        # - **11**: ActionTrail
        # - **12**: Alibaba Cloud CDN
        # - **13**: Certificate Management Service
        # - **14**: Yunxiao
        # - **16**: Anti-DDoS
        # - **17**: Web Application Firewall (WAF)
        # - **18**: Object Storage Service (OSS)
        # - **19**: PolarDB cloud-native relational database
        # - **20**: ApsaraDB RDS for PostgreSQL database
        # - **21**: Microservices DPI engine
        # - **22**: File Storage NAS
        # - **23**: Data Security Center
        # - **24**: Elastic IP Address
        # - **25**: EIAM
        # - **26**: PolarDB-X
        # - **27**: Elasticsearch
        self.asset_type = asset_type
        # The server vendor. Valid values:
        # 
        # - **0**: Alibaba Cloud asset
        # - **1**: Non-cloud asset
        # - **2**: IDC asset
        # - **3**, **4**, **5**, **7**: Other cloud assets
        # - **8**: Lightweight asset
        self.vendor = vendor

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

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

