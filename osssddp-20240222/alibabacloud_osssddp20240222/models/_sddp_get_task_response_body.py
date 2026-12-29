# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_osssddp20240222 import models as main_models
from darabonba.model import DaraModel

class SddpGetTaskResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        task_detail: main_models.SddpGetTaskResponseBodyTaskDetail = None,
    ):
        # The unique ID of the request.
        self.request_id = request_id
        # The task details, including the scheduling configuration, scan scope, enabling status, and run time.
        self.task_detail = task_detail

    def validate(self):
        if self.task_detail:
            self.task_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.task_detail is not None:
            result['TaskDetail'] = self.task_detail.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TaskDetail') is not None:
            temp_model = main_models.SddpGetTaskResponseBodyTaskDetail()
            self.task_detail = temp_model.from_map(m.get('TaskDetail'))

        return self

class SddpGetTaskResponseBodyTaskDetail(DaraModel):
    def __init__(
        self,
        concurrency: int = None,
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
        # The number of concurrent scans configured for the task.
        self.concurrency = concurrency
        # The time when the task was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The ID of the recognition task.
        self.id = id
        # Specifies whether incremental scan is enabled for the task. A value of true indicates that incremental scan is enabled. A value of false indicates that incremental scan is disabled.
        self.increment_scan = increment_scan
        # The ID of the data asset instance. This operation returns the name of the bucket that corresponds to the task.
        self.instance_id = instance_id
        # The saved immediate scan option. A value of true indicates that immediate scheduling is required when the configuration is saved.
        self.instantly_scan = instantly_scan
        # The end time of the last run. The value is a UNIX timestamp in milliseconds. If the end time is not recorded, the value is empty.
        self.last_end_time = last_end_time
        # The completion time of the last run, which corresponds to LastEndTime. The value is a UNIX timestamp in milliseconds. If the completion time is not recorded, the value is empty.
        self.last_finish_time = last_finish_time
        # The start time of the last run. The value is a UNIX timestamp in milliseconds. If no run records exist, the value is empty.
        self.last_start_time = last_start_time
        # The name of the recognition task, which is the bucket name.
        self.name = name
        # The ID of the OSS region.
        self.region_id = region_id
        # The saved periodic scheduling configuration, returned as a JSON object string. After parsing, intervalType is a string and can be EveryDay, EveryWeek, or EveryMonth. runHour and runMinute are integers. intervalDate is the date value within the period, ranging from 1 to 7 for weekly schedules and 1 to 28 for monthly schedules. For complete rules, see ScanPeriodConfig in SddpCreateTask.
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
        # The scheduling switch of the recognition task. A value of 1 indicates that the task is enabled and allows periodic scheduling. A value of 2 indicates that the task is paused, and no subsequent periodic tasks are generated during the pause. You can modify the status by calling SddpUpdateTaskStatus.
        self.status = status
        # The saved scan scope, returned as a JSON object string. After parsing, type is an integer. A value of 0 indicates the entire bucket, and 1 indicates filtering by conditions. bucketList is a string array. include and exclude are optional objects that contain the string keys path, prefix, and fileType. sampleRate and depth are optional integers. instantlyScan and incrementScan are booleans that record the immediate scan and incremental scan settings saved when the task is created or updated. For complete rules, see UnStructIdentifyRange in SddpCreateTask.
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
        if self.concurrency is not None:
            result['Concurrency'] = self.concurrency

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
        if m.get('Concurrency') is not None:
            self.concurrency = m.get('Concurrency')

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

