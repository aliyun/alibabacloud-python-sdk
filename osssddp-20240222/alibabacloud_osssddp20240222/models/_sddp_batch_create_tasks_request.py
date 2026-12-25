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
        # The list of bucket names, separated by commas. The names must be unique, and all buckets must reside in the region specified by BucketRegionId.
        # 
        # This parameter is required.
        self.bucket_list = bucket_list
        # The ID of the OSS region where the buckets reside. Specify this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The number of concurrent scanning tasks. The value must be a positive integer. Default value: 4.
        self.concurrency = concurrency
        # Specifies whether to scan based on the incremental window. Set this parameter to true if the periodic task only needs to check new or modified objects within the window. Set this parameter to false or omit it if you want to scan the configured scope in each round. The sampling and directory depth configurations in UnStructIdentifyRange still apply.
        self.increment_scan = increment_scan
        # Specifies whether to start the first scan as soon as possible. Set this parameter to true if you enable the identification feature for the first time and want to obtain results as soon as possible. Set this parameter to false or omit it if you want the scan to start at the beginning of the scheduled period.
        self.instantly_scan = instantly_scan
        # The language of the localizable text in the response. Common values are zh_cn (Simplified Chinese) and en_us (English).
        self.lang = lang
        # The periodic scheduling configuration. Pass a serialized JSON object string when you call the operation.
        # 
        # | Key | JSON type | Required | Description |
        # | --- | --- | --- | --- |
        # | intervalType | string | Yes | The scheduling interval. Valid values: EveryDay, EveryWeek, and EveryMonth. |
        # | runHour | integer | Yes | The hour at which the task is scheduled to run. Valid values: 0 to 23. |
        # | runMinute | integer | Yes | The minute at which the task is scheduled to run. Valid values: 0 to 59. |
        # | intervalDate | string | Required for weekly or monthly schedules | The day within the period. Specify a numeric string, such as "1". This parameter can be omitted for daily schedules. |
        # 
        # - EveryDay: The task is scheduled at the specified time every day. This is suitable for buckets that are updated frequently. You can omit intervalDate.
        # - EveryWeek: The task is scheduled on the selected days of the week. This is suitable for weekly summary objects. Valid values for intervalDate: 1 to 7, which correspond to Monday to Sunday.
        # - EveryMonth: The task is scheduled on the selected days of the month. This is suitable for monthly archiving. Valid values for intervalDate: 1 to 28.
        # 
        # For example, schedule the task to run at 02:00 every Monday.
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
        # The scanning scope. Pass a serialized JSON object string when you call the operation. The bucket names and their order in bucketList must exactly match those in BucketList. All buckets share the same scope and sampling configurations.
        # 
        # | Key | JSON type | Required | Description |
        # | --- | --- | --- | --- |
        # | type | integer | Yes | The scope type. 0: the entire bucket. This is suitable for unified identification by bucket. 1: specific objects selected by using include and exclude. This is suitable for limiting business directories or excluding archive directories. |
        # | bucketList | string[] | Yes | The list of bucket names to scan. |
        # | include | object | No | Optional when type is set to 1. Retains only objects that meet the configured inclusion conditions. If omitted, no inclusion scope is specified. |
        # | exclude | object | No | Optional when type is set to 1. Excludes objects that match any of the configured exclusion conditions. If omitted, no objects are excluded. |
        # | sampleRate | integer | No | The denominator of the sampling ratio. Valid values: 10, 100, 1000, and 10000, which correspond to sampling ratios of 1/10, 1/100, 1/1000, and 1/10000. If omitted, a full scan is performed. |
        # | depth | integer | No | The maximum scanning depth. Valid values: 1 to 10. The depth of root-level objects is 1, and the depth of reports/a.pdf is 2. If omitted, all levels are scanned. |
        # 
        # include and exclude use the same filtering structure. The following three keys are optional strings. Separate multiple values with commas, such as ".pdf,.csv".
        # 
        # | Key | Matching method | Example |
        # | --- | --- | --- |
        # | path | Matches any directory level where the object resides. Use directory names or relative paths without leading or trailing slashes. | "reports,finance/daily" |
        # | prefix | Matches the file name prefix after the directory is removed. | "invoice-,report-" |
        # | fileType | Matches the file name suffix. Use suffixes with a period to limit the file extensions. | ".pdf,.csv" |
        # 
        # For example, scan PDF and CSV files in the reports directory, exclude the reports/archive directory and its subdirectories, sample 1/100 of the files, and read up to the third level.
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

