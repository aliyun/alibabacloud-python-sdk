# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeOnceTaskLeafRecordPageRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        end_time: int = None,
        page_size: int = None,
        relate_info: bool = None,
        resource_directory_account_id: int = None,
        source: str = None,
        start_time: int = None,
        status_list: List[str] = None,
        task_id: str = None,
        task_type: str = None,
    ):
        # The number of the current page in a paging query.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The timestamp of the end time.
        self.end_time = end_time
        # The maximum number of entries to return per page in a paging query. Default value: 20.
        # 
        # This parameter is required.
        self.page_size = page_size
        # Specifies whether to associate extended information.
        # 
        # This parameter is required.
        self.relate_info = relate_info
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source of the request.
        self.source = source
        # The timestamp of the start time.
        self.start_time = start_time
        # The list of statuses.
        self.status_list = status_list
        # The ID of the task to retrieve.
        self.task_id = task_id
        # The task type. Valid values:
        # - **IMAGE_SCAN**: image scanning.
        # - **IMAGE_REGISTRY_PULL**: image asset synchronization.
        # 
        # This parameter is required.
        self.task_type = task_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.relate_info is not None:
            result['RelateInfo'] = self.relate_info

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source is not None:
            result['Source'] = self.source

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RelateInfo') is not None:
            self.relate_info = m.get('RelateInfo')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

