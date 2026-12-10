# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAiOutboundTaskListRequest(DaraModel):
    def __init__(
        self,
        create_time_end: int = None,
        create_time_start: int = None,
        current_page: int = None,
        instance_id: str = None,
        page_size: int = None,
        search_key: str = None,
        status: int = None,
        type: int = None,
    ):
        # The end time for task creation. The value is a timestamp in milliseconds.
        self.create_time_end = create_time_end
        # The start time for task creation. The value is a timestamp in milliseconds.
        self.create_time_start = create_time_start
        # The page number to query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The AICCS instance ID.
        # You can obtain the ID in the <b>Instance Management</b> section of the left-side navigation pane in the [Artificial Intelligence Cloud Call Service console](https://aiccs.console.aliyun.com/overview).
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The number of entries per page. The value must be greater than **0**. Default value: **20**.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The filter condition.
        # 
        # > Matches the task ID or performs a fuzzy match on the task name.
        self.search_key = search_key
        # The task status. Valid values:
        # 
        # - **0**: not started.
        # - **1**: in progress.
        # - **2**: paused by the system.
        # - **3**: paused manually.
        # - **4**: completed.
        # - **5**: terminated.
        self.status = status
        # The task type. Valid values:
        # 
        # - **2**: predictive outbound call.
        # - **3**: automatic outbound call.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.create_time_end is not None:
            result['CreateTimeEnd'] = self.create_time_end

        if self.create_time_start is not None:
            result['CreateTimeStart'] = self.create_time_start

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.search_key is not None:
            result['SearchKey'] = self.search_key

        if self.status is not None:
            result['Status'] = self.status

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreateTimeEnd') is not None:
            self.create_time_end = m.get('CreateTimeEnd')

        if m.get('CreateTimeStart') is not None:
            self.create_time_start = m.get('CreateTimeStart')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SearchKey') is not None:
            self.search_key = m.get('SearchKey')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

