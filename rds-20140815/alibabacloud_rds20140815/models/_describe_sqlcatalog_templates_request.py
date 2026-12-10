# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSQLCatalogTemplatesRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        database_name: str = None,
        end_time: str = None,
        include_sql: bool = None,
        include_trend: bool = None,
        max_results: int = None,
        next_token: str = None,
        region_id: str = None,
        sqltype: str = None,
        sort_by: str = None,
        sort_order: str = None,
        start_time: str = None,
        table_keyword: str = None,
        time_bucket_interval: str = None,
        window_analysis: bool = None,
    ):
        # The ID of the ApsaraDB RDS instance.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The name of the primary database. This parameter supports single-value exact match filtering.
        self.database_name = database_name
        # The end time of the window. The time must be in RFC 3339 format and include the time zone. The window is left-closed and right-open, with a maximum duration of 7 days.
        self.end_time = end_time
        # Specifies whether to return the parameterized SQL text in window mode. Default value: false.
        self.include_sql = include_sql
        # Specifies whether to return the bucketed trend for the fixed top 5 members by total execution count in window mode.
        self.include_trend = include_trend
        # The maximum number of entries to return per page. Default value: 100. Maximum value: 500.
        self.max_results = max_results
        # The opaque cursor for the next page. If the cursor becomes invalid due to catalog changes, retry the query from the first page.
        self.next_token = next_token
        # The ID of the region where the instance resides. The request uses the ApsaraDB RDS endpoint of this region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The SQL type. This parameter supports single-value exact match filtering, such as SELECT.
        self.sqltype = sqltype
        # The field by which to sort the normal list. Valid values: EXECUTION_COUNT_7D, ERROR_RATE_7D, AVG_LATENCY_US_7D, MAX_LATENCY_US_7D, ROWS_EXAMINED_7D, FIRST_SEEN_AT, and LAST_SEEN_AT. For window analysis, the original interval enumerations are used.
        self.sort_by = sort_by
        # The sort order for the normal template list. Valid values: ASC and DESC. Default value: DESC. This parameter is not supported for window analysis.
        self.sort_order = sort_order
        # The start time of the window. The time must be in RFC 3339 format and include the time zone. This parameter is required when WindowAnalysis is set to true.
        self.start_time = start_time
        # The text keyword of the tables involved in the normal template list. The match is case-sensitive and literal. This parameter does not indicate table member matching and is not supported for window analysis.
        self.table_keyword = table_keyword
        # The bucket width for the window trend. Valid values: 1m, 5m, 15m, 1h, 6h, and 1d. By default, the bucket width is adaptive, and the total number of data points is up to 1,000.
        self.time_bucket_interval = time_bucket_interval
        # Specifies whether to explicitly enable the selected window analysis. By default, the 7-day profile list is retained.
        self.window_analysis = window_analysis

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.database_name is not None:
            result['DatabaseName'] = self.database_name

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.include_sql is not None:
            result['IncludeSQL'] = self.include_sql

        if self.include_trend is not None:
            result['IncludeTrend'] = self.include_trend

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.sqltype is not None:
            result['SQLType'] = self.sqltype

        if self.sort_by is not None:
            result['SortBy'] = self.sort_by

        if self.sort_order is not None:
            result['SortOrder'] = self.sort_order

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.table_keyword is not None:
            result['TableKeyword'] = self.table_keyword

        if self.time_bucket_interval is not None:
            result['TimeBucketInterval'] = self.time_bucket_interval

        if self.window_analysis is not None:
            result['WindowAnalysis'] = self.window_analysis

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DatabaseName') is not None:
            self.database_name = m.get('DatabaseName')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('IncludeSQL') is not None:
            self.include_sql = m.get('IncludeSQL')

        if m.get('IncludeTrend') is not None:
            self.include_trend = m.get('IncludeTrend')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('SQLType') is not None:
            self.sqltype = m.get('SQLType')

        if m.get('SortBy') is not None:
            self.sort_by = m.get('SortBy')

        if m.get('SortOrder') is not None:
            self.sort_order = m.get('SortOrder')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('TableKeyword') is not None:
            self.table_keyword = m.get('TableKeyword')

        if m.get('TimeBucketInterval') is not None:
            self.time_bucket_interval = m.get('TimeBucketInterval')

        if m.get('WindowAnalysis') is not None:
            self.window_analysis = m.get('WindowAnalysis')

        return self

