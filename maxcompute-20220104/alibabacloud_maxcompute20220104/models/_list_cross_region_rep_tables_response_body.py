# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListCrossRegionRepTablesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListCrossRegionRepTablesResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The query result, which includes the table replication details on the current page. If matching replication tasks are found, pagination information is also returned.
        self.data = data
        # The error code returned when the request fails. For example, if the page number is less than 1, ILLEGAL_ARGUMENT is returned.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code of the request. A value of 200 indicates that the query is successful.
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
            temp_model = main_models.ListCrossRegionRepTablesResponseBodyData()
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

class ListCrossRegionRepTablesResponseBodyData(DaraModel):
    def __init__(
        self,
        cross_region_rep_tables: List[main_models.ListCrossRegionRepTablesResponseBodyDataCrossRegionRepTables] = None,
        page_number: int = None,
        page_size: int = None,
        total_count: int = None,
    ):
        # The list of table replication details on the current page. If no matching replication tasks are found or no matching tables exist on the current page, an empty list is returned.
        self.cross_region_rep_tables = cross_region_rep_tables
        # The page number used for the current query.
        self.page_number = page_number
        # The actual maximum number of entries per page used for the current query.
        self.page_size = page_size
        # The total number of internal tables that match the query conditions. Only tables that have a cluster storage path are counted.
        self.total_count = total_count

    def validate(self):
        if self.cross_region_rep_tables:
            for v1 in self.cross_region_rep_tables:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['crossRegionRepTables'] = []
        if self.cross_region_rep_tables is not None:
            for k1 in self.cross_region_rep_tables:
                result['crossRegionRepTables'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['pageNumber'] = self.page_number

        if self.page_size is not None:
            result['pageSize'] = self.page_size

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cross_region_rep_tables = []
        if m.get('crossRegionRepTables') is not None:
            for k1 in m.get('crossRegionRepTables'):
                temp_model = main_models.ListCrossRegionRepTablesResponseBodyDataCrossRegionRepTables()
                self.cross_region_rep_tables.append(temp_model.from_map(k1))

        if m.get('pageNumber') is not None:
            self.page_number = m.get('pageNumber')

        if m.get('pageSize') is not None:
            self.page_size = m.get('pageSize')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListCrossRegionRepTablesResponseBodyDataCrossRegionRepTables(DaraModel):
    def __init__(
        self,
        backup_data_version_time: str = None,
        consistent_partition_cnt: int = None,
        delay: int = None,
        is_consistent: bool = None,
        is_partitioned: bool = None,
        partition_cnt: int = None,
        primary_data_version_time: str = None,
        project_name: str = None,
        schema_name: str = None,
        table_id: str = None,
        table_name: str = None,
    ):
        # The data version time in the backup region. For partitioned tables with partition statistics, the backup version time of the same partition mentioned above is used. The format is yyyy-MM-dd HH:mm:ss, and the time zone is UTC+8.
        self.backup_data_version_time = backup_data_version_time
        # The number of partitions with identical primary and secondary data versions among the partitions involved in the statistics. This field applies to partitioned tables.
        self.consistent_partition_cnt = consistent_partition_cnt
        # The difference between the data version time in the primary region and the corresponding backup version time, in milliseconds.
        self.delay = delay
        # Indicates whether the primary and secondary data versions are consistent. For non-partitioned tables, the primary and secondary versions of the table are compared. For partitioned tables, true is returned only when partition statistics are obtained and all partitions involved in the statistics are consistent.
        self.is_consistent = is_consistent
        # Indicates whether the table is a partitioned table. Valid values:
        # - true: The table is a partitioned table.
        # - false: The table is a non-partitioned table.
        self.is_partitioned = is_partitioned
        # The number of partitions involved in consistency statistics. Only partitions whose data versions can be read on both the primary and secondary sides are counted. This field applies to partitioned tables.
        self.partition_cnt = partition_cnt
        # The data version time in the primary region. For partitioned tables with partition statistics, the latest primary region version time among the partitions involved in the statistics is used. The format is yyyy-MM-dd HH:mm:ss, and the time zone is UTC+8.
        self.primary_data_version_time = primary_data_version_time
        # The name of the MaxCompute project that serves as the replication source.
        self.project_name = project_name
        # The name of the schema to which the table belongs.
        self.schema_name = schema_name
        # The table ID. This field is not returned in the current API implementation.
        self.table_id = table_id
        # The name of the table.
        self.table_name = table_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_data_version_time is not None:
            result['backupDataVersionTime'] = self.backup_data_version_time

        if self.consistent_partition_cnt is not None:
            result['consistentPartitionCnt'] = self.consistent_partition_cnt

        if self.delay is not None:
            result['delay'] = self.delay

        if self.is_consistent is not None:
            result['isConsistent'] = self.is_consistent

        if self.is_partitioned is not None:
            result['isPartitioned'] = self.is_partitioned

        if self.partition_cnt is not None:
            result['partitionCnt'] = self.partition_cnt

        if self.primary_data_version_time is not None:
            result['primaryDataVersionTime'] = self.primary_data_version_time

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.schema_name is not None:
            result['schemaName'] = self.schema_name

        if self.table_id is not None:
            result['tableId'] = self.table_id

        if self.table_name is not None:
            result['tableName'] = self.table_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupDataVersionTime') is not None:
            self.backup_data_version_time = m.get('backupDataVersionTime')

        if m.get('consistentPartitionCnt') is not None:
            self.consistent_partition_cnt = m.get('consistentPartitionCnt')

        if m.get('delay') is not None:
            self.delay = m.get('delay')

        if m.get('isConsistent') is not None:
            self.is_consistent = m.get('isConsistent')

        if m.get('isPartitioned') is not None:
            self.is_partitioned = m.get('isPartitioned')

        if m.get('partitionCnt') is not None:
            self.partition_cnt = m.get('partitionCnt')

        if m.get('primaryDataVersionTime') is not None:
            self.primary_data_version_time = m.get('primaryDataVersionTime')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('schemaName') is not None:
            self.schema_name = m.get('schemaName')

        if m.get('tableId') is not None:
            self.table_id = m.get('tableId')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        return self

