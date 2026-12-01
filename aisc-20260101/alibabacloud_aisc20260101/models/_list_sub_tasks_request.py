# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSubTasksRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        only_running: bool = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        root_task_id: str = None,
        task_type: str = None,
    ):
        # The current page number.
        self.current_page = current_page
        # Specifies whether to query only running subtasks. If set to true, all running subtasks of the current tenant are queried across root tasks. In this case, RootTaskId is not required.
        self.only_running = only_running
        # The page size.
        self.page_size = page_size
        # The ID of the resource directory account.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the root task returned upon task submission.
        self.root_task_id = root_task_id
        # The task type.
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

        if self.only_running is not None:
            result['OnlyRunning'] = self.only_running

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.root_task_id is not None:
            result['RootTaskId'] = self.root_task_id

        if self.task_type is not None:
            result['TaskType'] = self.task_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('OnlyRunning') is not None:
            self.only_running = m.get('OnlyRunning')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RootTaskId') is not None:
            self.root_task_id = m.get('RootTaskId')

        if m.get('TaskType') is not None:
            self.task_type = m.get('TaskType')

        return self

