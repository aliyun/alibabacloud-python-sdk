# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListOperationProcessRequest(DaraModel):
    def __init__(
        self,
        check_id: int = None,
        current_page: int = None,
        end_time: int = None,
        instance_id: str = None,
        page_size: int = None,
        realtime: bool = None,
        resource_directory_account_id: int = None,
        service_name: str = None,
        start_time: int = None,
        status_codes: List[int] = None,
        task_ids: List[str] = None,
        task_sources: List[str] = None,
        task_types: List[str] = None,
    ):
        # The ID of the check item filtered in real-time mode. This parameter takes effect only when Realtime is set to true.
        self.check_id = check_id
        # The page number of the current page displayed during paging in a paged query.
        self.current_page = current_page
        # The end time of the query based on the task completion time. Unit: milliseconds.
        self.end_time = end_time
        # The instance ID of the asset filtered in real-time mode. This parameter takes effect only when Realtime is set to true.
        self.instance_id = instance_id
        # The page size.
        self.page_size = page_size
        # Specifies whether to query real-time check tasks. A value of true indicates that real-time tasks are queried. A value of false or an empty value indicates that the original task query is used.
        self.realtime = realtime
        # The ID of the member accounts in the resource folder. The member accounts are Alibaba Cloud accounts.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The identifier of the cloud service that triggers the filter in real-time mode. This parameter takes effect only when Realtime is set to true.
        self.service_name = service_name
        # The start time of the query based on the task creation time. Unit: milliseconds.
        self.start_time = start_time
        # The list of task status codes.
        self.status_codes = status_codes
        # The list of task IDs.
        self.task_ids = task_ids
        # The list of task sources.
        self.task_sources = task_sources
        # The task type. Valid values:
        # - CHECK_ALL: Full check.
        # - CHECK_POLICY: Check executed based on the check items of the configured policy.
        # - CHECK_SCHEDULE: Scheduled check.
        # - CHECK_ITEM: Check executed based on specified check items.
        # - CHECK_INSTANCE: Check executed based on specified check items and instances.
        self.task_types = task_types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.realtime is not None:
            result['Realtime'] = self.realtime

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.service_name is not None:
            result['ServiceName'] = self.service_name

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status_codes is not None:
            result['StatusCodes'] = self.status_codes

        if self.task_ids is not None:
            result['TaskIds'] = self.task_ids

        if self.task_sources is not None:
            result['TaskSources'] = self.task_sources

        if self.task_types is not None:
            result['TaskTypes'] = self.task_types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Realtime') is not None:
            self.realtime = m.get('Realtime')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ServiceName') is not None:
            self.service_name = m.get('ServiceName')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('StatusCodes') is not None:
            self.status_codes = m.get('StatusCodes')

        if m.get('TaskIds') is not None:
            self.task_ids = m.get('TaskIds')

        if m.get('TaskSources') is not None:
            self.task_sources = m.get('TaskSources')

        if m.get('TaskTypes') is not None:
            self.task_types = m.get('TaskTypes')

        return self

