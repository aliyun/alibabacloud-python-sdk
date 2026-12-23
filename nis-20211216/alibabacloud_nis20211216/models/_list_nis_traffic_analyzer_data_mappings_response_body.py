# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_nis20211216 import models as main_models
from darabonba.model import DaraModel

class ListNisTrafficAnalyzerDataMappingsResponseBody(DaraModel):
    def __init__(
        self,
        mappings: List[main_models.ListNisTrafficAnalyzerDataMappingsResponseBodyMappings] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        self.mappings = mappings
        self.max_results = max_results
        self.next_token = next_token
        self.request_id = request_id
        self.total_count = total_count

    def validate(self):
        if self.mappings:
            for v1 in self.mappings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Mappings'] = []
        if self.mappings is not None:
            for k1 in self.mappings:
                result['Mappings'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.mappings = []
        if m.get('Mappings') is not None:
            for k1 in m.get('Mappings'):
                temp_model = main_models.ListNisTrafficAnalyzerDataMappingsResponseBodyMappings()
                self.mappings.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListNisTrafficAnalyzerDataMappingsResponseBodyMappings(DaraModel):
    def __init__(
        self,
        creation_time: str = None,
        data_source_id: str = None,
        data_source_owner_id: str = None,
        data_source_region_id: str = None,
        data_source_type: str = None,
        mapping_id: str = None,
        mapping_name: str = None,
        status: str = None,
        traffic_analyzer_id: str = None,
    ):
        self.creation_time = creation_time
        self.data_source_id = data_source_id
        self.data_source_owner_id = data_source_owner_id
        self.data_source_region_id = data_source_region_id
        self.data_source_type = data_source_type
        self.mapping_id = mapping_id
        self.mapping_name = mapping_name
        self.status = status
        self.traffic_analyzer_id = traffic_analyzer_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_owner_id is not None:
            result['DataSourceOwnerId'] = self.data_source_owner_id

        if self.data_source_region_id is not None:
            result['DataSourceRegionId'] = self.data_source_region_id

        if self.data_source_type is not None:
            result['DataSourceType'] = self.data_source_type

        if self.mapping_id is not None:
            result['MappingId'] = self.mapping_id

        if self.mapping_name is not None:
            result['MappingName'] = self.mapping_name

        if self.status is not None:
            result['Status'] = self.status

        if self.traffic_analyzer_id is not None:
            result['TrafficAnalyzerId'] = self.traffic_analyzer_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceOwnerId') is not None:
            self.data_source_owner_id = m.get('DataSourceOwnerId')

        if m.get('DataSourceRegionId') is not None:
            self.data_source_region_id = m.get('DataSourceRegionId')

        if m.get('DataSourceType') is not None:
            self.data_source_type = m.get('DataSourceType')

        if m.get('MappingId') is not None:
            self.mapping_id = m.get('MappingId')

        if m.get('MappingName') is not None:
            self.mapping_name = m.get('MappingName')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TrafficAnalyzerId') is not None:
            self.traffic_analyzer_id = m.get('TrafficAnalyzerId')

        return self

