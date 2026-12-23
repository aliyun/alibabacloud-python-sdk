# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddNisTrafficAnalyzerDataMappingRequest(DaraModel):
    def __init__(
        self,
        data_source_id: str = None,
        data_source_owner_id: str = None,
        data_source_region_id: str = None,
        data_source_type: str = None,
        dry_run: bool = None,
        mapping_name: str = None,
        traffic_analyzer_id: str = None,
    ):
        # 待关联的数据源 ID。业务必填。TrFlowlog 和 VpcFlowlog 填写流日志 ID，不能填写转发路由器、VPC 或交换机 ID；CbwpMetric 填写共享带宽实例 ID。
        self.data_source_id = data_source_id
        # 数据源所属账号 ID，使用数字字符串。当前账号接入可不传；该参数不提供跨账号访问授权。
        self.data_source_owner_id = data_source_owner_id
        # 数据源所在的地域 ID。业务必填。请填写数据源的实际地域，且该地域需支持所选类型的数据源接入。
        self.data_source_region_id = data_source_region_id
        # 业务必填。数据源类型，区分大小写。
        # 
        # - `TrFlowlog`：转发路由器流日志。
        # - `VpcFlowlog`：VPC 流日志。
        # - `CbwpMetric`：共享带宽指标数据。
        self.data_source_type = data_source_type
        # 是否只校验请求。
        # 
        # - `true`：校验参数、资源归属和接入条件，不创建映射；校验通过返回错误码 `DryRunOperation`。
        # - `false` 或不传：执行添加。
        self.dry_run = dry_run
        # 数据源映射的名称，用于识别该关联。
        self.mapping_name = mapping_name
        # 流量分析器 ID。业务必填，不能省略。分析器需属于当前调用账号且处于允许添加数据源的状态。
        self.traffic_analyzer_id = traffic_analyzer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_owner_id is not None:
            result['DataSourceOwnerId'] = self.data_source_owner_id

        if self.data_source_region_id is not None:
            result['DataSourceRegionId'] = self.data_source_region_id

        if self.data_source_type is not None:
            result['DataSourceType'] = self.data_source_type

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.mapping_name is not None:
            result['MappingName'] = self.mapping_name

        if self.traffic_analyzer_id is not None:
            result['TrafficAnalyzerId'] = self.traffic_analyzer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceOwnerId') is not None:
            self.data_source_owner_id = m.get('DataSourceOwnerId')

        if m.get('DataSourceRegionId') is not None:
            self.data_source_region_id = m.get('DataSourceRegionId')

        if m.get('DataSourceType') is not None:
            self.data_source_type = m.get('DataSourceType')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('MappingName') is not None:
            self.mapping_name = m.get('MappingName')

        if m.get('TrafficAnalyzerId') is not None:
            self.traffic_analyzer_id = m.get('TrafficAnalyzerId')

        return self

