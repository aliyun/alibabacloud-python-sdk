# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpModifyTaskRequest(DaraModel):
    def __init__(
        self,
        bucket_name: str = None,
        bucket_region_id: str = None,
        concurrency: int = None,
        id: int = None,
        increment_scan: bool = None,
        instantly_scan: bool = None,
        lang: str = None,
        scan_period_config: str = None,
        un_struct_identify_range: str = None,
    ):
        # The name of the OSS bucket.
        # 
        # This parameter is required.
        self.bucket_name = bucket_name
        # The ID of the region where the OSS bucket resides. Specify this region when you call the operation.
        # 
        # This parameter is required.
        self.bucket_region_id = bucket_region_id
        # The new scan concurrency. The value must be a positive integer. If this parameter is omitted, the existing configuration is used.
        self.concurrency = concurrency
        # The ID of the identification task. The value must match the task in the specified region and bucket.
        self.id = id
        # Specifies whether to scan based on the incremental window. Set this parameter to true if the periodic task only needs to check new or modified objects within the window. Set this parameter to false or leave it empty if you want to scan the configured scope in each cycle. The sampling rate and directory depth specified in UnStructIdentifyRange still apply.
        self.increment_scan = increment_scan
        # Specifies whether to start the first scan as soon as possible. Set this parameter to true if you enable the identification feature for the first time and want to obtain results as soon as possible. Set this parameter to false or leave it empty if you want the scan to start at the scheduled time.
        self.instantly_scan = instantly_scan
        # The language of the localizable text in the response. Common values are zh_cn for Simplified Chinese and en_us for English.
        self.lang = lang
        # The periodic scheduling configuration. Pass a serialized JSON object string when you call the operation.
        # 
        # | Key | JSON type | Required | Description |
        # | --- | --- | --- | --- |
        # | `intervalType` | string | Yes | The scheduling cycle. Valid values: `EveryDay`, `EveryWeek`, and `EveryMonth`. |
        # | `runHour` | integer | Yes | The hour for the scheduled execution. Valid values: 0 to 23. |
        # | `runMinute` | integer | Yes | The minute for the scheduled execution. Valid values: 0 to 59. |
        # | `intervalDate` | string | Required for weekly or monthly schedules | The day within the cycle. Enter a numeric string, such as `"1"`. This parameter can be omitted for daily schedules. |
        # 
        # - EveryDay: Schedules the task at the specified time every day. This is suitable for buckets that are updated frequently. You can omit intervalDate.
        # - EveryWeek: Schedules the task on the selected days of the week. This is suitable for objects that are aggregated weekly. Valid values for intervalDate: 1 to 7, which correspond to Monday to Sunday.
        # - EveryMonth: Schedules the task on the selected days of the month. This is suitable for monthly archiving. Valid values for intervalDate: 1 to 28.
        # 
        # For example, schedule the task at 02:00 every Monday.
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
        # The scan scope. Pass a serialized JSON object string when you call the operation. For bucketList, specify only the bucket defined by BucketName.
        # 
        # | Key | JSON type | Required | Description |
        # | --- | --- | --- | --- |
        # | `type` | integer | Yes | `0`: Scans the entire bucket. This is suitable for unified identification by bucket. `1`: Selects objects based on include and exclude rules. This is suitable for limiting business directories or excluding archive directories. |
        # | `bucketList` | string[] | Yes | The list of bucket names to scan. |
        # | `include` | object | No | Optional when `type` is set to `1`. Retains only objects that meet the configured inclusion conditions. If omitted, no inclusion scope is specified. |
        # | `exclude` | object | No | Optional when `type` is set to `1`. Excludes objects that match any configured exclusion condition. If omitted, no objects are excluded. |
        # | `sampleRate` | integer | No | The denominator of the sampling rate. Valid values: `10`, `100`, `1000`, and `10000`, which correspond to sampling rates of 1/10, 1/100, 1/1000, and 1/10000. If omitted, a full scan is performed. |
        # | `depth` | integer | No | The maximum scan depth. Valid values: 1 to 10. The depth of root-level objects is 1, and the depth of `reports/a.pdf` is 2. If omitted, all levels are scanned. |
        # 
        # The include and exclude rules use the same filtering structure. The following three keys are optional strings. Separate multiple values with commas, such as `".pdf,.csv"`.
        # 
        # | Key | Matching method | Example |
        # | --- | --- | --- |
        # | `path` | Matches any directory level where the object resides. Use directory names or relative paths without leading or trailing slashes. | `"reports,finance/daily"` |
        # | `prefix` | Matches the file name prefix after the directory is removed. | `"invoice-,report-"` |
        # | `fileType` | Matches the file name suffix. Use a suffix with a period to restrict the file extension. | `".pdf,.csv"` |
        # 
        # For example, scan PDF and CSV files in the reports directory, exclude the reports/archive directory and its subdirectories, sample 1/100 of the files, and read up to the third level.
        # 
        # ```json
        # {
        #   "type": 1,
        #   "bucketList": [
        #     "example-archive"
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
        if self.bucket_name is not None:
            result['BucketName'] = self.bucket_name

        if self.bucket_region_id is not None:
            result['BucketRegionId'] = self.bucket_region_id

        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency

        if self.id is not None:
            result['Id'] = self.id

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
        if m.get('BucketName') is not None:
            self.bucket_name = m.get('BucketName')

        if m.get('BucketRegionId') is not None:
            self.bucket_region_id = m.get('BucketRegionId')

        if m.get('Concurrency') is not None:
            self.concurrency = m.get('Concurrency')

        if m.get('Id') is not None:
            self.id = m.get('Id')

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

