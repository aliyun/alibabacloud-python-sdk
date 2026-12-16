# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAttackSurfacePathEventRequest(DaraModel):
    def __init__(
        self,
        asset_region_id: str = None,
        asset_sub_type: int = None,
        asset_type: int = None,
        criteria: str = None,
        current_page: int = None,
        instance_id: str = None,
        lang: str = None,
        page_size: int = None,
        vendor: int = None,
    ):
        # The region ID of the asset. This parameter is actually required. If it is left empty, an invalid parameter error is returned.
        self.asset_region_id = asset_region_id
        # The subtype encoding of the cloud service asset, which is interpreted together with AssetType. Valid values:
        # - When AssetType is **0** (ECS): **100**.
        # - When AssetType is **1** (load balancing): **0** for CLB, **1** for ALB, and **3** for NLB.
        # - When AssetType is **9** (VPC): **0** for NAT and **1** for EIP.
        # This parameter is required.
        # 
        # This parameter is required.
        self.asset_sub_type = asset_sub_type
        # The asset type encoding of the cloud service asset in the cloud asset platform encoding system. This parameter forms a triplet with Vendor and AssetSubType to locate the asset type. Valid values:
        # - **0**: ECS.
        # - **1**: load balancing (CLB/ALB/NLB).
        # - **3**: ApsaraDB RDS.
        # - **4**: ApsaraDB for MongoDB.
        # - **5**: ApsaraDB for Redis.
        # - **9**: VPC (NAT/EIP).
        # - **12**: Alibaba Cloud CDN.
        # - **13**: Certificate.
        # - **17**: WAF.
        # - **18**: OSS.
        # - **30**: API Gateway.
        # - **38**: ECI.
        # - **40**: Function Compute.
        # - **50**: Domain name.
        # - **53**: PAI.
        # - **71**: ApsaraDB for Memcache.
        # This parameter is required and used together with Vendor, AssetSubType, region, and instance ID to locate the destination asset.
        # 
        # This parameter is required.
        self.asset_type = asset_type
        # The advanced filter conditions in JSON string format. The structure is {"combinator":"AND or OR","rules":[{"name":"filter key","operator":"operator","value":"filter value"}]}. The rules can be nested. Supported filter keys:
        # - **pathName**: Fuzzy match by path name description.
        # - **pathVerifyStatus**: The path verification status. If the operator is **NE**, it means not equal to; otherwise, it means equal to. Valid values: **NOT_TRIGGERED** (verification not triggered), **PROCESSING** (verifying), **COMPLETED** (completed), **FAILED** (failed), and **TIMEOUT** (timed out).
        self.criteria = criteria
        # The page number of the returned page. Default value: 1.
        self.current_page = current_page
        # The instance ID of the destination asset. This parameter is actually required. If it is left empty, an invalid parameter error is returned.
        self.instance_id = instance_id
        # The rendering language for the path name and path type descriptions. Default value: **zh**. Valid values:
        # - **zh**: Chinese.
        # - **en**: English.
        self.lang = lang
        # The maximum number of entries to return on each page during paging in a paged query. Default value: **10**. Maximum value: 200.
        self.page_size = page_size
        # The vendor code of the cloud service asset. Valid values:
        # - **0**: Alibaba Cloud.
        # - **3**: Tencent Cloud.
        # - **4**: Huawei Cloud.
        # - **5**: Azure.
        # - **7**: AWS.
        # - **14**: Volcengine.
        # - **16**: GCP.
        # This parameter is required and used to locate the destination asset of the path.
        # 
        # This parameter is required.
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_region_id is not None:
            result['AssetRegionId'] = self.asset_region_id

        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.criteria is not None:
            result['Criteria'] = self.criteria

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetRegionId') is not None:
            self.asset_region_id = m.get('AssetRegionId')

        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('Criteria') is not None:
            self.criteria = m.get('Criteria')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

