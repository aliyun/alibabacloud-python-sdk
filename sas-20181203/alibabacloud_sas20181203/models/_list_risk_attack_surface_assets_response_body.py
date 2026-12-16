# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ListRiskAttackSurfaceAssetsResponseBody(DaraModel):
    def __init__(
        self,
        page_info: main_models.ListRiskAttackSurfaceAssetsResponseBodyPageInfo = None,
        request_id: str = None,
        risk_assets: List[main_models.ListRiskAttackSurfaceAssetsResponseBodyRiskAssets] = None,
    ):
        # The pagination information.
        self.page_info = page_info
        # The ID of the request.
        self.request_id = request_id
        # The list of risky assets. Each item represents an attack surface risk record where the cloud asset serves as the endpoint.
        self.risk_assets = risk_assets

    def validate(self):
        if self.page_info:
            self.page_info.validate()
        if self.risk_assets:
            for v1 in self.risk_assets:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_info is not None:
            result['PageInfo'] = self.page_info.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['RiskAssets'] = []
        if self.risk_assets is not None:
            for k1 in self.risk_assets:
                result['RiskAssets'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageInfo') is not None:
            temp_model = main_models.ListRiskAttackSurfaceAssetsResponseBodyPageInfo()
            self.page_info = temp_model.from_map(m.get('PageInfo'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.risk_assets = []
        if m.get('RiskAssets') is not None:
            for k1 in m.get('RiskAssets'):
                temp_model = main_models.ListRiskAttackSurfaceAssetsResponseBodyRiskAssets()
                self.risk_assets.append(temp_model.from_map(k1))

        return self

class ListRiskAttackSurfaceAssetsResponseBodyRiskAssets(DaraModel):
    def __init__(
        self,
        asset_sub_type: int = None,
        asset_type: int = None,
        id: int = None,
        instance_id: str = None,
        instance_name: str = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        path_cnt: int = None,
        path_statistics: main_models.ListRiskAttackSurfaceAssetsResponseBodyRiskAssetsPathStatistics = None,
        region_id: str = None,
        tags: List[str] = None,
        uuid: str = None,
        vendor: int = None,
    ):
        # The asset subtype code of the cloud service asset. This parameter is interpreted together with AssetType. Known valid values:
        # - When AssetType is 0 (ECS): **100**.
        # - When AssetType is 1 (Load balancing): **0** indicates CLB, **1** indicates ALB, and **3** indicates NLB.
        # - When AssetType is 9 (VPC): **0** indicates NAT gateway, and **1** indicates EIP.
        self.asset_sub_type = asset_sub_type
        # The asset type code of the cloud service asset in the cloud asset platform coding system. This parameter, together with Vendor and AssetSubType, forms a triplet to locate the asset type. Known valid values:
        # - **0**: ECS.
        # - **1**: Load balancing (CLB, ALB, or NLB).
        # - **3**: ApsaraDB RDS.
        # - **4**: ApsaraDB for MongoDB.
        # - **5**: ApsaraDB for Redis.
        # - **9**: VPC (NAT gateway or EIP).
        # - **12**: CDN.
        # - **13**: Certificate.
        # - **17**: WAF.
        # - **18**: OSS.
        # - **30**: API Gateway.
        # - **38**: ECI.
        # - **40**: Function Compute.
        # - **50**: Domain name.
        # - **53**: PAI.
        # - **71**: ApsaraDB for Memcache.
        self.asset_type = asset_type
        # The ID of the risky asset record. This ID can be used as the value for the id filter key in Criteria.
        self.id = id
        # The instance ID of the cloud service asset.
        self.instance_id = instance_id
        # The instance name. For ECS assets, the value is the machine name from the basic asset information in Security Center. For non-ECS assets, the value is the instance name from the cloud asset details. If the instance name cannot be obtained, the instance ID is used.
        self.instance_name = instance_name
        # The public IP address of the server. This field is returned only for ECS assets. For non-ECS assets, this field is empty.
        self.internet_ip = internet_ip
        # The private IP address of the server. This field is returned only for ECS assets. For non-ECS assets, this field is empty.
        self.intranet_ip = intranet_ip
        # The number of reachable attack paths that end at this asset. If the value is empty, 0 is returned.
        self.path_cnt = path_cnt
        # The statistics of risk levels for attack paths that end at this asset. The paths are counted in tiers based on path scores and thresholds.
        self.path_statistics = path_statistics
        # The region ID of the asset.
        # > For the mappings between region IDs and region names, see [Regions and zones](https://help.aliyun.com/document_detail/40654.html).
        self.region_id = region_id
        # The list of asset risk tags.
        self.tags = tags
        # The UUID of the asset. For ECS assets, the value is the UUID of the Security Center agent on the server. For non-ECS assets, the value is the cloud service instance ID.
        self.uuid = uuid
        # The vendor code of the cloud service asset. Valid values:
        # - **0**: Alibaba Cloud.
        # - **3**: Tencent Cloud.
        # - **4**: Huawei Cloud.
        # - **5**: Azure.
        # - **7**: AWS.
        # - **14**: Volcengine.
        # - **16**: GCP.
        self.vendor = vendor

    def validate(self):
        if self.path_statistics:
            self.path_statistics.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asset_sub_type is not None:
            result['AssetSubType'] = self.asset_sub_type

        if self.asset_type is not None:
            result['AssetType'] = self.asset_type

        if self.id is not None:
            result['Id'] = self.id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.path_cnt is not None:
            result['PathCnt'] = self.path_cnt

        if self.path_statistics is not None:
            result['PathStatistics'] = self.path_statistics.to_map()

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.tags is not None:
            result['Tags'] = self.tags

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AssetSubType') is not None:
            self.asset_sub_type = m.get('AssetSubType')

        if m.get('AssetType') is not None:
            self.asset_type = m.get('AssetType')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('PathCnt') is not None:
            self.path_cnt = m.get('PathCnt')

        if m.get('PathStatistics') is not None:
            temp_model = main_models.ListRiskAttackSurfaceAssetsResponseBodyRiskAssetsPathStatistics()
            self.path_statistics = temp_model.from_map(m.get('PathStatistics'))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Tags') is not None:
            self.tags = m.get('Tags')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

class ListRiskAttackSurfaceAssetsResponseBodyRiskAssetsPathStatistics(DaraModel):
    def __init__(
        self,
        high_cnt: int = None,
        low_cnt: int = None,
        medium_cnt: int = None,
    ):
        # The number of high-risk paths. A path is considered high-risk if its score is not lower than the high-risk threshold. The default threshold is 80 and can be configured on the server.
        self.high_cnt = high_cnt
        # The number of low-risk paths. A path is considered low-risk if its score is lower than the medium-risk threshold. The default threshold is 50 and can be configured on the server.
        self.low_cnt = low_cnt
        # The number of medium-risk paths. A path is considered medium-risk if its score is not lower than the medium-risk threshold (default: 50) and lower than the high-risk threshold (default: 80). The thresholds can be configured on the server.
        self.medium_cnt = medium_cnt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.high_cnt is not None:
            result['HighCnt'] = self.high_cnt

        if self.low_cnt is not None:
            result['LowCnt'] = self.low_cnt

        if self.medium_cnt is not None:
            result['MediumCnt'] = self.medium_cnt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('HighCnt') is not None:
            self.high_cnt = m.get('HighCnt')

        if m.get('LowCnt') is not None:
            self.low_cnt = m.get('LowCnt')

        if m.get('MediumCnt') is not None:
            self.medium_cnt = m.get('MediumCnt')

        return self

class ListRiskAttackSurfaceAssetsResponseBodyPageInfo(DaraModel):
    def __init__(
        self,
        count: int = None,
        current_page: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The number of entries returned on the current page in a paged query.
        self.count = count
        # The current page number returned in a paged query.
        self.current_page = current_page
        # The number of entries returned per page. Default value: 10.
        self.page_size = page_size
        # The total number of risky assets that meet the filter conditions.
        self.total_count = total_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

