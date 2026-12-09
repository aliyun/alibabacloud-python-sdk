# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSQLPatternsRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        end_time: str = None,
        keyword: str = None,
        lang: str = None,
        order: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        sql_pattern_hash: int = None,
        start_time: str = None,
        user_name: str = None,
    ):
        # The cluster ID.
        # > You can call the [DescribeDBClusters](https://help.aliyun.com/document_detail/129857.html) operation to query the details of all AnalyticDB for MySQL clusters in a specified region, including the cluster ID.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The end time of the query. Format: <i>yyyy-MM-ddTHH:mm:ssZ</i> (UTC time).
        # > The end time must be later than the start time.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The SQL keyword.
        self.keyword = keyword
        # The language of the file title for downloaded files and some error messages. Valid values:
        # - **zh**: Simplified Chinese (default).
        # - **en**: English.
        # - **ja**: Japanese.
        # - **zh-tw**: Traditional Chinese.
        self.lang = lang
        # Specifies the sorting of the query results by a specified field. The format is a JSON string. Example: `[{"Field":"AverageQueryTime","Type":"Asc"}]`. The parameters are as follows:
        # - `Field`: the sorting field. Valid values:
        #     - `PatternCreationTime`: the earliest commit time of the pattern within the query time range.
        #     - `AverageQueryTime`: the average total time consumed by the pattern within the query time range.
        #     - `MaxQueryTime`: the maximum total time consumed by the pattern within the query time range.
        #     - `AverageExecutionTime`: the average time taken to execute the pattern within the query time range.
        #     - `MaxExecutionTime`: the maximum time taken to execute the pattern within the query time range.
        #     - `AveragePeakMemory`: the average peak memory of the pattern within the query time range.
        #     - `MaxPeakMemory`: the maximum peak memory of the pattern within the query time range.
        #     - `AverageScanSize`: the average amount of data read by the pattern within the query time range.
        #     - `MaxScanSize`: the maximum amount of data read by the pattern within the query time range.
        #     - `QueryCount`: the number of executions of the pattern within the query time range.
        #     - `FailedCount`: the number of failures of the pattern within the query time range.
        # 
        # - `Type`: the sorting order. Valid values (case-insensitive):
        #     - `Asc`: ascending order.
        #     - `Desc`: descending order.
        # 
        # This parameter is required.
        self.order = order
        # The page number. The value must be a positive integer that does not exceed the maximum value of the Integer data type.
        # > If you do not specify this parameter, the default value is **1**.
        self.page_number = page_number
        # The number of entries per page. Valid values:
        # - **30**
        # - **50**
        # - **100**
        # 
        # > If you do not specify this parameter, the default value is **30**.
        self.page_size = page_size
        # The region ID.
        # > You can call the [DescribeRegions](https://help.aliyun.com/document_detail/143074.html) operation to query the regions and zones supported by AnalyticDB for MySQL, including the region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The hash value of the SQL pattern, which is used to filter specific SQL patterns.
        self.sql_pattern_hash = sql_pattern_hash
        # The start time of the query. Format: <i>yyyy-MM-ddTHH:mm:ssZ</i> (UTC time).
        # 
        # > - You can only query data from the last 14 days. For example, if the current time is 2021-11-22T12:00:00Z, the earliest data you can query is from 2021-11-09T12:00:00Z.
        # > - The interval between the start time and the end time of the query cannot exceed 24 hours.
        # 
        # This parameter is required.
        self.start_time = start_time
        # The username.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.order is not None:
            result['Order'] = self.order

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sql_pattern_hash is not None:
            result['SqlPatternHash'] = self.sql_pattern_hash

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.user_name is not None:
            result['UserName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SqlPatternHash') is not None:
            self.sql_pattern_hash = m.get('SqlPatternHash')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('UserName') is not None:
            self.user_name = m.get('UserName')

        return self

