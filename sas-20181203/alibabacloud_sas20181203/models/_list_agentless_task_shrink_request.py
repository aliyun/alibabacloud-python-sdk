# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAgentlessTaskShrinkRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        end_time: int = None,
        internet_ip: str = None,
        intranet_ip: str = None,
        lang: str = None,
        machine_name: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        root_task: bool = None,
        root_task_id: str = None,
        start_time: int = None,
        status: int = None,
        target_name: str = None,
        target_type: int = None,
        task_id: str = None,
        task_id_list_shrink: str = None,
        uuid: str = None,
    ):
        # The page number of the current page during paging in a paged query.
        self.current_page = current_page
        # The timestamp of the end time.
        self.end_time = end_time
        # The public IP address of the asset to query.
        self.internet_ip = internet_ip
        # The private IP address of the asset to query.
        self.intranet_ip = intranet_ip
        # The language type. Valid values:  
        # 
        # - **zh**: Chinese
        # - **en**: English
        self.lang = lang
        # The instance name.
        self.machine_name = machine_name
        # The maximum number of entries to return on each page during paging in a paged query.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies whether to query root tasks. Valid values:
        # 
        # - **true**: root tasks
        # - **false**: subtasks
        self.root_task = root_task
        # The ID of the root task.
        self.root_task_id = root_task_id
        # The timestamp of the start time.
        self.start_time = start_time
        # The detection status. Valid values:
        # 
        # - **1**: detecting
        # - **2**: completed
        # - **3**: failed
        # - **4**: timed out
        self.status = status
        # The name of the detection object.
        self.target_name = target_name
        # The object type of the scanned object. Valid values:
        # 
        # - **1**: snapshot 
        # - **2**: image
        self.target_type = target_type
        # The ID of the root task. This parameter is required if you query the subtasks under a root task.
        self.task_id = task_id
        # The list of task IDs to return. A maximum of 100 IDs can be specified. RootTask must be specified, and this parameter cannot be specified together with TaskId. If RootTask is set to true, root tasks are queried. If RootTask is set to false, subtasks are queried, and cross-root task queries are allowed. If RootTaskId is also specified, the intersection is returned.
        self.task_id_list_shrink = task_id_list_shrink
        # The UUID of the server to query.
        self.uuid = uuid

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

        if self.internet_ip is not None:
            result['InternetIp'] = self.internet_ip

        if self.intranet_ip is not None:
            result['IntranetIp'] = self.intranet_ip

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.machine_name is not None:
            result['MachineName'] = self.machine_name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.root_task is not None:
            result['RootTask'] = self.root_task

        if self.root_task_id is not None:
            result['RootTaskId'] = self.root_task_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status is not None:
            result['Status'] = self.status

        if self.target_name is not None:
            result['TargetName'] = self.target_name

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.task_id_list_shrink is not None:
            result['TaskIdList'] = self.task_id_list_shrink

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('InternetIp') is not None:
            self.internet_ip = m.get('InternetIp')

        if m.get('IntranetIp') is not None:
            self.intranet_ip = m.get('IntranetIp')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('MachineName') is not None:
            self.machine_name = m.get('MachineName')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RootTask') is not None:
            self.root_task = m.get('RootTask')

        if m.get('RootTaskId') is not None:
            self.root_task_id = m.get('RootTaskId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetName') is not None:
            self.target_name = m.get('TargetName')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TaskIdList') is not None:
            self.task_id_list_shrink = m.get('TaskIdList')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

