# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeTasksRequest(DaraModel):
    def __init__(
        self,
        page_number: int = None,
        page_size: int = None,
        security_token: str = None,
        target_id: str = None,
        task_id: str = None,
    ):
        # The page number of the task list.
        # - Minimum value: 1.
        # - Default value: 1.
        self.page_number = page_number
        # The paging Settings for the number of entries per page in a paged query.
        # - Maximum value: 50.
        # - Default value: 10.
        self.page_size = page_size
        self.security_token = security_token
        # The ID of the object to which the task belongs. The value can be a gateway ID or an express synchronization group ID.
        # 
        # This parameter is required.
        self.target_id = target_id
        # The task ID. If this parameter is left empty, all tasks are listed.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.target_id is not None:
            result['TargetId'] = self.target_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('TargetId') is not None:
            self.target_id = m.get('TargetId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

