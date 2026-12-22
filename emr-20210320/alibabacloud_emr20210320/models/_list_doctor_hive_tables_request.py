# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListDoctorHiveTablesRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        date_time: str = None,
        max_results: int = None,
        next_token: str = None,
        order_by: str = None,
        order_type: str = None,
        region_id: str = None,
        table_names: List[str] = None,
    ):
        # The cluster ID.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The date and time in ISO 8601 format. Example: 2023-01-01 represents January 1, 2023.
        # 
        # This parameter is required.
        self.date_time = date_time
        # The maximum number of records to return in a single request.
        self.max_results = max_results
        # The pagination token that specifies the starting position for the next query.
        self.next_token = next_token
        # The sort criterion. Valid values:
        # 
        # - partitionNum: the number of partitions.
        # - totalFileCount: the total number of files.
        # - largeFileCount: the number of large files. A large file is larger than 1 GB in size.
        # - mediumFileCount: the number of medium files. A medium file is 128 MB to 1 GB in size.
        # - smallFileCount: the number of small files. A small file is 10 MB to 128 MB in size.
        # - tinyFileCount: the number of tiny files. A tiny file is larger than 0 MB and smaller than 10 MB in size.
        # - emptyFileCount: the number of empty files. An empty file is 0 MB in size.
        # - largeFileRatio: the proportion of large files. A large file is larger than 1 GB in size.
        # - mediumFileRatio: the proportion of medium files. A medium file is 128 MB to 1 GB in size.
        # - smallFileRatio: the proportion of small files. A small file is 10 MB to 128 MB in size.
        # - tinyFileRatio: the proportion of tiny files. A tiny file is larger than 0 MB and smaller than 10 MB in size.
        # - emptyFileRatio: the proportion of empty files. An empty file is 0 MB in size.
        # - hotDataSize: the size of hot data. Hot data refers to data accessed within the last 7 days.
        # - warmDataSize: the size of warm data. Warm data refers to data not accessed within the last 7 days but accessed within the last 30 days.
        # - coldDataSize: the size of cold data. Cold data refers to data not accessed within the last 30 days but accessed within the last 90 days.
        # - freezeDataSize: the size of frozen data. Frozen data refers to data not accessed within the last 90 days.
        # - totalDataSize: the total data size.
        # - hotDataRatio: the proportion of hot data. Hot data refers to data accessed within the last 7 days.
        # - warmDataRatio: the proportion of warm data. Warm data refers to data not accessed within the last 7 days but accessed within the last 30 days.
        # - coldDataRatio: the proportion of cold data. Cold data refers to data not accessed within the last 30 days but accessed within the last 90 days.
        # - freezeDataRatio: the proportion of frozen data. Frozen data refers to data not accessed within the last 90 days.
        # - totalFileDayGrowthCount: the daily increment of the total number of files.
        # - largeFileDayGrowthCount: the daily increment of the number of large files. A large file is larger than 1 GB in size.
        # - mediumFileDayGrowthCount: the daily increment of the number of medium files. A medium file is 128 MB to 1 GB in size.
        # - smallFileDayGrowthCount: the daily increment of the number of small files. A small file is 10 MB to 128 MB in size.
        # - tinyFileDayGrowthCount: the daily increment of the number of tiny files. A tiny file is larger than 0 MB and smaller than 10 MB in size.
        # - emptyFileDayGrowthCount: the daily increment of the number of empty files. An empty file is 0 MB in size.
        # - hotDataDayGrowthSize: the daily increment of the hot data size. Hot data refers to data accessed within the last 7 days.
        # - warmDataDayGrowthSize: the daily increment of the warm data size. Warm data refers to data not accessed within the last 7 days but accessed within the last 30 days.
        # - coldDataDayGrowthSize: the daily increment of the cold data size. Cold data refers to data not accessed within the last 30 days but accessed within the last 90 days.
        # - freezeDataDayGrowthSize: the daily increment of the frozen data size. Frozen data refers to data not accessed within the last 90 days.
        # - totalDataDayGrowthSize: the daily increment of the total data size.
        # - totalFileCountDayGrowthRatio: the day-over-day growth rate of the total number of files.
        # - largeFileCountDayGrowthRatio: the day-over-day growth rate of the number of large files. A large file is larger than 1 GB in size.
        # - mediumFileCountDayGrowthRatio: the day-over-day growth rate of the number of medium files. A medium file is 128 MB to 1 GB in size.
        # - smallFileCountDayGrowthRatio: the day-over-day growth rate of the number of small files. A small file is 10 MB to 128 MB in size.
        # - tinyFileCountDayGrowthRatio: the day-over-day growth rate of the number of tiny files. A tiny file is larger than 0 MB and smaller than 10 MB in size.
        # - emptyFileCountDayGrowthRatio: the day-over-day growth rate of the number of empty files. An empty file is 0 MB in size.
        # - hotDataSizeDayGrowthRatio: the day-over-day growth rate of the hot data size. Hot data refers to data accessed within the last 7 days.
        # - warmDataSizeDayGrowthRatio: the day-over-day growth rate of the warm data size. Warm data refers to data not accessed within the last 7 days but accessed within the last 30 days.
        # - coldDataSizeDayGrowthRatio: the day-over-day growth rate of the cold data size. Cold data refers to data not accessed within the last 30 days but accessed within the last 90 days.
        # - freezeDataSizeDayGrowthRatio: the day-over-day growth rate of the frozen data size. Frozen data refers to data not accessed within the last 90 days.
        # - totalDataSizeDayGrowthRatio: the day-over-day growth rate of the total data size.
        self.order_by = order_by
        # The sort order. Valid values:
        # 
        # - ASC: ascending order.
        # 
        # - DESC: descending order.
        self.order_type = order_type
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The list of table names used to filter the results.
        self.table_names = table_names

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.date_time is not None:
            result['DateTime'] = self.date_time

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.order_by is not None:
            result['OrderBy'] = self.order_by

        if self.order_type is not None:
            result['OrderType'] = self.order_type

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.table_names is not None:
            result['TableNames'] = self.table_names

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('DateTime') is not None:
            self.date_time = m.get('DateTime')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OrderBy') is not None:
            self.order_by = m.get('OrderBy')

        if m.get('OrderType') is not None:
            self.order_type = m.get('OrderType')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TableNames') is not None:
            self.table_names = m.get('TableNames')

        return self

