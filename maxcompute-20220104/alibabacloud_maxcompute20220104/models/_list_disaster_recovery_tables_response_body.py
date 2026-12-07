# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListDisasterRecoveryTablesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListDisasterRecoveryTablesResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The query results of zone-disaster recovery tables in the project.
        self.data = data
        # The error code. This parameter is empty if the query is successful.
        self.error_code = error_code
        # The error message. This parameter is empty if the query is successful.
        self.error_msg = error_msg
        # The HTTP status code in the response body. This parameter is empty if the query is successful.
        self.http_code = http_code
        # The unique identifier of the request. You can use this ID to troubleshoot issues.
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
            temp_model = main_models.ListDisasterRecoveryTablesResponseBodyData()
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

class ListDisasterRecoveryTablesResponseBodyData(DaraModel):
    def __init__(
        self,
        disaster_recoveries_tables: List[main_models.ListDisasterRecoveryTablesResponseBodyDataDisasterRecoveriesTables] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of tables on the current page. If no records exist on the current page, the list is [] and the pagination fields are omitted in the response.
        self.disaster_recoveries_tables = disaster_recoveries_tables
        # The current page number.
        self.page_number = page_number
        # The actual page size.
        self.page_size = page_size
        # The total number of tables that meet the filtering conditions.
        self.total_count = total_count

    def validate(self):
        if self.disaster_recoveries_tables:
            for v1 in self.disaster_recoveries_tables:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['disasterRecoveriesTables'] = []
        if self.disaster_recoveries_tables is not None:
            for k1 in self.disaster_recoveries_tables:
                result['disasterRecoveriesTables'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.disaster_recoveries_tables = []
        if m.get('disasterRecoveriesTables') is not None:
            for k1 in m.get('disasterRecoveriesTables'):
                temp_model = main_models.ListDisasterRecoveryTablesResponseBodyDataDisasterRecoveriesTables()
                self.disaster_recoveries_tables.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListDisasterRecoveryTablesResponseBodyDataDisasterRecoveriesTables(DaraModel):
    def __init__(
        self,
        az_status: Dict[str, float] = None,
        data_size: int = None,
        id: int = None,
        is_partitioned: bool = None,
        last_modified_time: int = None,
        project_name: str = None,
        region: str = None,
        schema_name: str = None,
        table_name: str = None,
    ):
        # The key is the zone ID, and the value is the disaster recovery coverage percentage of the table. For partitioned tables, this value is calculated based on the proportion of partitions included in the statistics that meet the disaster recovery storage conditions. For non-partitioned tables, the value is 0 or 100. The same percentage is returned for the same table across all configured zones.
        self.az_status = az_status
        # The logical data size of the table, in bytes. For partitioned tables, this value is the sum of the data sizes of the partitions included in the statistics.
        self.data_size = data_size
        # This field is not returned by the current API operation.
        self.id = id
        # Specifies whether the table is a partitioned table.
        self.is_partitioned = is_partitioned
        # The last modification time, represented as a UNIX timestamp in milliseconds. For partitioned tables, this value is the most recent modification time among the partitions included in the statistics. If the time is missing, 0 is returned.
        self.last_modified_time = last_modified_time
        # The name of the project to which the table belongs.
        self.project_name = project_name
        # This field is not returned by the current API operation.
        self.region = region
        # The name of the schema to which the table belongs.
        self.schema_name = schema_name
        # The name of the table.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.az_status is not None:
            result['azStatus'] = self.az_status

        if self.data_size is not None:
            result['dataSize'] = self.data_size

        if self.id is not None:
            result['id'] = self.id

        if self.is_partitioned is not None:
            result['isPartitioned'] = self.is_partitioned

        if self.last_modified_time is not None:
            result['lastModifiedTime'] = self.last_modified_time

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region is not None:
            result['region'] = self.region

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('azStatus') is not None:
            self.az_status = m.get('azStatus')

        if m.get('dataSize') is not None:
            self.data_size = m.get('dataSize')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('isPartitioned') is not None:
            self.is_partitioned = m.get('isPartitioned')

        if m.get('lastModifiedTime') is not None:
            self.last_modified_time = m.get('lastModifiedTime')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

