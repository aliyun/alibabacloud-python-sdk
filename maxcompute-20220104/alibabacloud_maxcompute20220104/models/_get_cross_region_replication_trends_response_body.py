# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetCrossRegionReplicationTrendsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetCrossRegionReplicationTrendsResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The query result, which contains a list of daily cross-region replication trends.
        self.data = data
        # The error code returned when the request fails. If the date is not a valid yyyy-MM-dd date, ILLEGAL_ARGUMENT is returned.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request. The value is 200 if the query is successful, or 400 if the date format is invalid.
        self.http_code = http_code
        # The unique identifier of the request. You can provide this value for troubleshooting.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetCrossRegionReplicationTrendsResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetCrossRegionReplicationTrendsResponseBodyData(DaraModel):
    def __init__(
        self,
        cross_region_replication_trends: List[main_models.GetCrossRegionReplicationTrendsResponseBodyDataCrossRegionReplicationTrends] = None,
    ):
        # The list of cross-region replication trend records. If no matching replication tasks exist, the list is empty.
        self.cross_region_replication_trends = cross_region_replication_trends

    def validate(self):
        if self.cross_region_replication_trends:
            for v1 in self.cross_region_replication_trends:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['crossRegionReplicationTrends'] = []
        if self.cross_region_replication_trends is not None:
            for k1 in self.cross_region_replication_trends:
                result['crossRegionReplicationTrends'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cross_region_replication_trends = []
        if m.get('crossRegionReplicationTrends') is not None:
            for k1 in m.get('crossRegionReplicationTrends'):
                temp_model = main_models.GetCrossRegionReplicationTrendsResponseBodyDataCrossRegionReplicationTrends()
                self.cross_region_replication_trends.append(temp_model.from_map(k1))

        return self

class GetCrossRegionReplicationTrendsResponseBodyDataCrossRegionReplicationTrends(DaraModel):
    def __init__(
        self,
        date_time: str = None,
        project_name: str = None,
        replicated_data_size: int = None,
        replication_flow_size: int = None,
        total_data_size: int = None,
    ):
        # The statistical date to which the trend record belongs.
        self.date_time = date_time
        # The name of the MaxCompute project that serves as the replication source.
        self.project_name = project_name
        # The amount of replicated data in the backup region on the statistical date.
        self.replicated_data_size = replicated_data_size
        # The cross-region replication traffic corresponding to the trend record. If no transmission record is matched for the day within the query range, 0 is returned.
        self.replication_flow_size = replication_flow_size
        # The total data volume of the source project on the statistical date.
        self.total_data_size = total_data_size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.date_time is not None:
            result['dateTime'] = self.date_time

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.replicated_data_size is not None:
            result['replicatedDataSize'] = self.replicated_data_size

        if self.replication_flow_size is not None:
            result['replicationFlowSize'] = self.replication_flow_size

        if self.total_data_size is not None:
            result['totalDataSize'] = self.total_data_size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dateTime') is not None:
            self.date_time = m.get('dateTime')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('replicatedDataSize') is not None:
            self.replicated_data_size = m.get('replicatedDataSize')

        if m.get('replicationFlowSize') is not None:
            self.replication_flow_size = m.get('replicationFlowSize')

        if m.get('totalDataSize') is not None:
            self.total_data_size = m.get('totalDataSize')

        return self

