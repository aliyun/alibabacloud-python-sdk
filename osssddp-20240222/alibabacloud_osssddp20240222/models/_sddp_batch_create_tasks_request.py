# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpBatchCreateTasksRequest(DaraModel):
    def __init__(
        self,
        bucket_list: str = None,
        bucket_region_id: str = None,
        concurrency: int = None,
        increment_scan: bool = None,
        instantly_scan: bool = None,
        lang: str = None,
        scan_period_config: str = None,
        un_struct_identify_range: str = None,
    ):
        # The list of bucket names, separated by commas. The names must be unique, and all buckets must be located in the region specified by BucketRegionId.
        # 
        # This parameter is required.
        self.bucket_list = bucket_list
        # The region ID of the OSS region to which the buckets belong. Specify this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The number of concurrent scans. The value must be a positive integer. Default value: 4.
        self.concurrency = concurrency
        # Specifies whether to scan based on the incremental window. Set to true if the periodic task only needs to check newly added or modified objects within the window. Set to false or omit this parameter if you want to scan the configured scope in each round. The sampling and directory depth configurations in UnStructIdentifyRange still apply.
        self.increment_scan = increment_scan
        # Specifies whether to start the first scan as soon as possible. Set to true if you are enabling recognition for the first time and want to obtain results as soon as possible. Set to false or omit this parameter if you want to start at the scheduled time.
        self.instantly_scan = instantly_scan
        # The language of the localizable text in the response. Common values are zh_cn (Simplified Chinese) and en_us (English).
        self.lang = lang
        # The periodic scheduling configuration. Specify a serialized JSON object string when you call the operation.
        # 
        # | Key | JSON type | Required | Description |
        # | --- | --- | --- | --- |
        # | `intervalType` | string | Yes | The scheduling interval. Valid values: `EveryDay`, `EveryWeek`, and `EveryMonth`. |
        # | `runHour` | integer | Yes | The hour of the scheduled execution, ranging from 0 to 23. |
        # | `runMinute` | integer | Yes | The minute of the scheduled execution, ranging from 0 to 59. |
        # | `intervalDate` | string | Required for weekly or monthly scheduling | The day within the interval. Specify a numeric string, such as `"1"`. This parameter can be omitted for daily scheduling. |
        # 
        # - `EveryDay`: Schedules the task at the specified time every day. This is suitable for buckets with high-frequency updates. You can omit intervalDate.
        # - `EveryWeek`: Schedules the task on the selected days of the week. This is suitable for weekly aggregated objects. The value of intervalDate ranges from 1 to 7, which correspond to Monday to Sunday.
        # - `EveryMonth`: Schedules the task on the selected days of the month. This is suitable for monthly archiving. The value of intervalDate ranges from 1 to 28.
        # 
        # For example, to schedule the task at 02:00 every Monday:
        # 
        # ```json
        # {
        #   "intervalType": "EveryWeek",
        #   "intervalDate": "1",
        #   "runHour": 2,
        #   "runMinute": 0
        # }
        # ```
        # 
        # This parameter is required.
        self.scan_period_config = scan_period_config
        # The scan scope. Specify a serialized JSON object string when you call the operation. The bucket names and their order in bucketList must exactly match those in BucketList. All buckets share the same scope and sampling configuration.
        # 
        # | Key | JSON type | Required | Description |
        # | --- | --- | --- | --- |
        # | `type` | integer | Yes | The scope type. A value of `0` specifies the entire bucket, which is suitable for unified recognition by bucket. A value of `1` specifies objects based on include and exclude, which is suitable for limiting business directories or excluding archive directories. |
        # | `bucketList` | string[] | Yes | The list of bucket names to scan. |
        # | `include` | object | No | Optional when `type=1`. Retains only objects that meet the configured inclusion conditions. If omitted, the inclusion scope is not limited. |
        # | `exclude` | object | No | Optional when `type=1`. Excludes objects that match any configured exclusion conditions. If omitted, no objects are excluded. |
        # | `sampleRate` | integer | No | The denominator of the sampling ratio. Valid values: `10`, `100`, `1000`, and `10000`, which correspond to sampling ratios of 1/10, 1/100, 1/1000, and 1/10000. If omitted, a full scan is performed. |
        # | `depth` | integer | No | The maximum scan depth, ranging from 1 to 10. The depth of root-level objects is 1, and the depth of `reports/a.pdf` is 2. If omitted, all levels are scanned. |
        # 
        # include and exclude use the same filtering structure. The following three keys are optional strings. Separate multiple values with commas, such as `".pdf,.csv"`.
        # 
        # | Key | Matching method | Example |
        # | --- | --- | --- |
        # | `path` | Matches any directory level where the object is located. Use directory names or relative paths without leading or trailing slashes. | `"reports,finance/daily"` |
        # | `prefix` | Matches the file name prefix after the directory is removed. | `"invoice-,report-"` |
        # | `fileType` | Matches the file name extension. Use extensions with a period to restrict the file type. | `".pdf,.csv"` |
        # 
        # For example, to scan PDF and CSV files in the reports directory, exclude the reports/archive directory and its subdirectories, sample 1/100 of the files, and read up to the third level:
        # 
        # ```json
        # {
        #   "type": 1,
        #   "bucketList": [
        #     "example-archive",
        #     "example-logs"
        #   ],
        #   "include": {
        #     "path": "reports",
        #     "fileType": ".pdf,.csv"
        #   },
        #   "exclude": {
        #     "path": "reports/archive"
        #   },
        #   "sampleRate": 100,
        #   "depth": 3
        # }
        # ```
        # 
        # This parameter is required.
        self.un_struct_identify_range = un_struct_identify_range

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.bucket_list is not None:
            result['BucketList'] = self.bucket_list

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency

        if self.increment_scan is not None:
            result['IncrementScan'] = self.increment_scan

        if self.instantly_scan is not None:
            result['InstantlyScan'] = self.instantly_scan

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.scan_period_config is not None:
            result['ScanPeriodConfig'] = self.scan_period_config

        if self.un_struct_identify_range is not None:
            result['UnStructIdentifyRange'] = self.un_struct_identify_range

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BucketList') is not None:
            self.bucket_list = m.get('BucketList')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Concurrency') is not None:
            self.concurrency = m.get('Concurrency')

        if m.get('IncrementScan') is not None:
            self.increment_scan = m.get('IncrementScan')

        if m.get('InstantlyScan') is not None:
            self.instantly_scan = m.get('InstantlyScan')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('ScanPeriodConfig') is not None:
            self.scan_period_config = m.get('ScanPeriodConfig')

        if m.get('UnStructIdentifyRange') is not None:
            self.un_struct_identify_range = m.get('UnStructIdentifyRange')

        return self

