# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnsDLQMessagePageQueryByGroupIdRequest(DaraModel):
    def __init__(
        self,
        begin_time: int = None,
        current_page: int = None,
        end_time: int = None,
        group_id: str = None,
        instance_id: str = None,
        page_size: int = None,
        task_id: str = None,
    ):
        # The start timestamp of the query range. Unit: milliseconds.
        # When you retrieve subsequent messages by using **TaskId**, the value of this parameter does not take effect. The start time specified in the first query is used by default.
        # 
        # This parameter is required.
        self.begin_time = begin_time
        # The current page number of messages to retrieve. The value starts from 1 and increments. The maximum value is 50. The page number cannot exceed the maximum number of pages when you retrieve messages.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The end timestamp of the query range. Unit: milliseconds.
        # When you retrieve subsequent messages by using **TaskId**, the value of this parameter does not take effect. The end time specified in the first query is used by default.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The ID of the consumer group to be queried.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The instance ID corresponding to the messages to be queried.
        self.instance_id = instance_id
        # The maximum number of messages to display per page during paging. Default value: 20. Minimum value: 5. Maximum value: 50.
        # When you retrieve subsequent messages by using **TaskId**, the settings of this parameter do not take effect. The number of messages per page specified in the first query is used by default.
        self.page_size = page_size
        # The ID of the query task. This parameter is not required for the first query but is required for retrieving subsequent messages. You can obtain this field from the result of the previous query.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.begin_time is not None:
            result['BeginTime'] = self.begin_time

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BeginTime') is not None:
            self.begin_time = m.get('BeginTime')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

