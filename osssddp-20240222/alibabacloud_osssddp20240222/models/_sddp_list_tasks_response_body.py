# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpListTasksResponseBody(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        items: List[main_models.SddpListTasksResponseBodyItems] = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The current page number.
        self.current_page = current_page
        # The list of OSS identification tasks on the current page.
        self.items = items
        # The number of entries returned per page.
        self.page_size = page_size
        # The unique identifier of the request. You can use this ID to query call records.
        self.request_id = request_id
        # The total number of entries that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.SddpListTasksResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class SddpListTasksResponseBodyItems(DaraModel):
    def __init__(
        self,
        gmt_create: int = None,
        id: int = None,
        increment_scan: bool = None,
        instance_id: str = None,
        instantly_scan: bool = None,
        last_end_time: int = None,
        last_finish_time: int = None,
        last_start_time: int = None,
        name: str = None,
        region_id: str = None,
        scan_period_config: str = None,
        status: int = None,
        un_struct_identify_range: str = None,
    ):
        # The time when the task was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The ID of the identification task.
        self.id = id
        # Indicates whether incremental scan is enabled for the task. Valid values:
        # - true: Enabled.
        # - false: Disabled.
        self.increment_scan = increment_scan
        # The ID of the data asset instance. This operation returns the name of the bucket that corresponds to the task.
        self.instance_id = instance_id
        # The saved immediate scan option. A value of true indicates that immediate scheduling is required when the configuration is saved.
        self.instantly_scan = instantly_scan
        # The end time of the last run. The value is a UNIX timestamp in milliseconds. This parameter is empty if the end time is not recorded.
        self.last_end_time = last_end_time
        # The completion time of the last run, which corresponds to LastEndTime. The value is a UNIX timestamp in milliseconds. This parameter is empty if the end time is not recorded.
        self.last_finish_time = last_finish_time
        # The start time of the last run. The value is a UNIX timestamp in milliseconds. This parameter is empty if no run records exist.
        self.last_start_time = last_start_time
        # The name of the identification task, which is the bucket name.
        self.name = name
        # The ID of the OSS region.
        self.region_id = region_id
        # The saved periodic scheduling configuration, returned as a JSON string. After parsing, intervalType is a string and can be EveryDay (daily), EveryWeek (weekly), or EveryMonth (monthly). runHour and runMinute are integers. intervalDate is the day value within the period, ranging from 1 to 7 for weekly and 1 to 28 for monthly. For complete rules, see ScanPeriodConfig in SddpCreateTask.
        # 
        # ```json
        # {
        #   "intervalType": "EveryWeek",
        #   "intervalDate": "1",
        #   "runHour": 2,
        #   "runMinute": 0
        # }
        # ```
        self.scan_period_config = scan_period_config
        # The scheduling status of the identification task. Valid values:
        # - 1: Enabled. Periodic scheduling is allowed.
        # - 2: Paused. Subsequent periodic tasks are not generated during the pause period.
        # You can modify the status by calling SddpUpdateTaskStatus.
        self.status = status
        # The saved scan scope, returned as a JSON string. After parsing, type is an integer. 0 indicates the entire bucket, and 1 indicates filtering by condition. bucketList is a string array. include and exclude are optional objects that contain the string keys path, prefix, and fileType. sampleRate and depth are optional integers. instantlyScan and incrementScan are booleans that record the immediate scan and incremental scan settings saved when the task is created or updated. For complete rules, see UnStructIdentifyRange in SddpCreateTask.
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
        #   "depth": 3,
        #   "instantlyScan": false,
        #   "incrementScan": true
        # }
        # ```
        self.un_struct_identify_range = un_struct_identify_range

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.id is not None:
            result['Id'] = self.id

        if self.increment_scan is not None:
            result['IncrementScan'] = self.increment_scan

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instantly_scan is not None:
            result['InstantlyScan'] = self.instantly_scan

        if self.last_end_time is not None:
            result['LastEndTime'] = self.last_end_time

        if self.last_finish_time is not None:
            result['LastFinishTime'] = self.last_finish_time

        if self.last_start_time is not None:
            result['LastStartTime'] = self.last_start_time

        if self.name is not None:
            result['Name'] = self.name

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.scan_period_config is not None:
            result['ScanPeriodConfig'] = self.scan_period_config

        if self.status is not None:
            result['Status'] = self.status

        if self.un_struct_identify_range is not None:
            result['UnStructIdentifyRange'] = self.un_struct_identify_range

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('IncrementScan') is not None:
            self.increment_scan = m.get('IncrementScan')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstantlyScan') is not None:
            self.instantly_scan = m.get('InstantlyScan')

        if m.get('LastEndTime') is not None:
            self.last_end_time = m.get('LastEndTime')

        if m.get('LastFinishTime') is not None:
            self.last_finish_time = m.get('LastFinishTime')

        if m.get('LastStartTime') is not None:
            self.last_start_time = m.get('LastStartTime')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ScanPeriodConfig') is not None:
            self.scan_period_config = m.get('ScanPeriodConfig')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UnStructIdentifyRange') is not None:
            self.un_struct_identify_range = m.get('UnStructIdentifyRange')

        return self

