# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_adb20190315 import models as main_models
from darabonba.model import DaraModel

class DescribeMaintenanceActionResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.DescribeMaintenanceActionResponseBodyItems] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_record_count: int = None,
    ):
        # The list of events.
        self.items = items
        # The page number.
        self.page_number = page_number
        # The number of entries per page.
        self.page_size = page_size
        # The request ID.
        self.request_id = request_id
        # The total number of entries.
        self.total_record_count = total_record_count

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
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_record_count is not None:
            result['TotalRecordCount'] = self.total_record_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeMaintenanceActionResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalRecordCount') is not None:
            self.total_record_count = m.get('TotalRecordCount')

        return self

class DescribeMaintenanceActionResponseBodyItems(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        dbcluster_id: str = None,
        dbtype: str = None,
        dbversion: str = None,
        deadline: str = None,
        id: int = None,
        modified_time: str = None,
        prepare_interval: str = None,
        region: str = None,
        result_info: str = None,
        start_time: str = None,
        status: str = None,
        switch_time: str = None,
        task_type: str = None,
    ):
        # The creation time of the O&M event. The time is in the `yyyy-MM-ddTHH:mm:ssZ` format (UTC time).
        self.created_time = created_time
        # The ID of the cluster involved in the O&M event.
        self.dbcluster_id = dbcluster_id
        # The engine type of the database.
        self.dbtype = dbtype
        # The database engine version number.
        self.dbversion = dbversion
        # The latest time within the adjustable range for the execution time of the O&M event. The time is in the `yyyy-MM-ddTHH:mm:ssZ` format (UTC time).
        self.deadline = deadline
        # The ID of the O&M event.
        self.id = id
        # The time when the switchover time of the O&M event is modified. The time is in the `yyyy-MM-ddTHH:mm:ssZ` format (UTC time).
        self.modified_time = modified_time
        # The preparation time required before the switchover of the O&M event. The time is in the `HH:mm:ss` format.
        self.prepare_interval = prepare_interval
        # The region ID of the region where the O&M event occurs.
        self.region = region
        # The execution result of the O&M event.
        # > This parameter is returned only when the value of `Status` is **FAILED** (the event is completed but the execution failed) or **CANCEL** (the event is canceled).
        self.result_info = result_info
        # The time when the O&M event is executed in the background. The time is in the `yyyy-MM-ddTHH:mm:ssZ` format (UTC time).
        self.start_time = start_time
        # The status of the event.
        # - If you set `IsHistory` to **0**, the status details of pending O&M events are returned. Valid values:
        #     - **WAITING_MODIFY**: waiting for the user to set the start time of the O&M event
        #     - **WAITING**: the O&M event is waiting to be processed
        #     - **PROCESSING**: the O&M event is being processed (you cannot modify the switchover time of an event in this state)
        # - If you set `IsHistory` to **1**, the status details of historical O&M events are returned. Valid values:
        #      - **SUCCESS**: the event is completed and executed successfully
        #      - **FAILED**: the event is completed but the execution failed
        #      - **CANCEL**: the event is canceled
        self.status = status
        # The expected switchover time of the O&M event. The time is in the `yyyy-MM-ddTHH:mm:ssZ` format (UTC time).
        self.switch_time = switch_time
        # The type of the O&M event.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbtype is not None:
            result['DBType'] = self.dbtype

        if self.dbversion is not None:
            result['DBVersion'] = self.dbversion

        if self.deadline is not None:
            result['Deadline'] = self.deadline

        if self.id is not None:
            result['Id'] = self.id

        if self.modified_time is not None:
            result['ModifiedTime'] = self.modified_time

        if self.prepare_interval is not None:
            result['PrepareInterval'] = self.prepare_interval

        if self.region is not None:
            result['Region'] = self.region

        if self.result_info is not None:
            result['ResultInfo'] = self.result_info

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.switch_time is not None:
            result['SwitchTime'] = self.switch_time

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBType') is not None:
            self.dbtype = m.get('DBType')

        if m.get('DBVersion') is not None:
            self.dbversion = m.get('DBVersion')

        if m.get('Deadline') is not None:
            self.deadline = m.get('Deadline')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ModifiedTime') is not None:
            self.modified_time = m.get('ModifiedTime')

        if m.get('PrepareInterval') is not None:
            self.prepare_interval = m.get('PrepareInterval')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('ResultInfo') is not None:
            self.result_info = m.get('ResultInfo')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SwitchTime') is not None:
            self.switch_time = m.get('SwitchTime')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

