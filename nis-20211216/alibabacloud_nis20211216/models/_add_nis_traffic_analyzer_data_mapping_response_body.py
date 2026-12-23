# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddNisTrafficAnalyzerDataMappingResponseBody(DaraModel):
    def __init__(
        self,
        mapping_id: str = None,
        mapping_name: str = None,
        request_id: str = None,
        traffic_analyzer_id: str = None,
    ):
        # 新建的数据源映射 ID。后续修改或移除映射时使用。
        self.mapping_id = mapping_id
        # 数据源映射的名称。
        self.mapping_name = mapping_name
        # 本次请求的 ID，用于定位调用问题。
        self.request_id = request_id
        # 该映射关联的流量分析器 ID。
        self.traffic_analyzer_id = traffic_analyzer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mapping_id is not None:
            result['MappingId'] = self.mapping_id

        if self.mapping_name is not None:
            result['MappingName'] = self.mapping_name

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.traffic_analyzer_id is not None:
            result['TrafficAnalyzerId'] = self.traffic_analyzer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MappingId') is not None:
            self.mapping_id = m.get('MappingId')

        if m.get('MappingName') is not None:
            self.mapping_name = m.get('MappingName')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TrafficAnalyzerId') is not None:
            self.traffic_analyzer_id = m.get('TrafficAnalyzerId')

        return self

