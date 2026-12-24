# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTriggersRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        order: str = None,
        project_name: str = None,
        sort: str = None,
        state: str = None,
        tag_selector: str = None,
    ):
        # The maximum number of files to return. Valid values: 0 to 100.
        # 
        # If this parameter is not specified or is set to 0, the default value is 100.
        self.max_results = max_results
        # The pagination token.
        # 
        # If the total number of files exceeds the value of MaxResults, this token is used for pagination. The list of file information is returned in lexicographical order starting from NextToken.
        # 
        # Leave this parameter empty when you call this operation for the first time.
        self.next_token = next_token
        # The sort order. Default value: DESC. Valid values:
        # 
        # - ASC: Ascending order.
        # - DESC: Descending order.
        self.order = order
        # The name of the project. For information about how to obtain the project name, see [Create a project](https://help.aliyun.com/document_detail/478153.html).
        # 
        # This parameter is required.
        self.project_name = project_name
        # The sort field. Valid values:
        # 
        # - CreateTime: Sorts by task creation time.
        # 
        # - UpdateTime: Sorts by task update time.
        self.sort = sort
        # The task status. Valid values:
        # 
        # - Ready: The task is ready. Newly created tasks are in the Ready state.
        # - Running: The task is running. This is the normal state of a running task.
        # - Failed: The task failed. An error occurred during task execution and the task cannot be automatically recovered.
        # - Suspended: The task is suspended.
        # - Succeeded: The task is completed.
        self.state = state
        # The custom task tags. If you specified the Tags parameter when creating a task, you can use this parameter to search for the task.
        self.tag_selector = tag_selector

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.order is not None:
            result['Order'] = self.order

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.sort is not None:
            result['Sort'] = self.sort

        if self.state is not None:
            result['State'] = self.state

        if self.tag_selector is not None:
            result['TagSelector'] = self.tag_selector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('Order') is not None:
            self.order = m.get('Order')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('Sort') is not None:
            self.sort = m.get('Sort')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('TagSelector') is not None:
            self.tag_selector = m.get('TagSelector')

        return self

