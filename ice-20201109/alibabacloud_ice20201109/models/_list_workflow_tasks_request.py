# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListWorkflowTasksRequest(DaraModel):
    def __init__(
        self,
        end_of_create_time: str = None,
        key_text: str = None,
        max_results: int = None,
        next_token: str = None,
        start_of_create_time: str = None,
        workflow_id: str = None,
        workflow_name: str = None,
    ):
        # The end time for the task creation time filter. Only the last 90 days are supported. Specify the time in ISO 8601 format in UTC (ending with Z).
        self.end_of_create_time = end_of_create_time
        # The file name or media asset ID. This parameter supports fuzzy match for TaskInput and has a maximum length of 32 characters.
        self.key_text = key_text
        # The maximum number of media workflow task instances to return. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The token for the next page in a continuous paging query. This parameter is not returned for the first page.
        self.next_token = next_token
        # The start time for the task creation time filter. Only the last 90 days are supported. Specify the time in ISO 8601 format in UTC (ending with Z).
        self.start_of_create_time = start_of_create_time
        # The ID of the workflow template. You can view the template ID in the [Intelligent Media Services console](https://ims.console.aliyun.com/settings/workflow/list) by choosing Configuration Management > Workflow Templates.
        self.workflow_id = workflow_id
        # The name of the workflow template.
        self.workflow_name = workflow_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_of_create_time is not None:
            result['EndOfCreateTime'] = self.end_of_create_time

        if self.key_text is not None:
            result['KeyText'] = self.key_text

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.start_of_create_time is not None:
            result['StartOfCreateTime'] = self.start_of_create_time

        if self.workflow_id is not None:
            result['WorkflowId'] = self.workflow_id

        if self.workflow_name is not None:
            result['WorkflowName'] = self.workflow_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndOfCreateTime') is not None:
            self.end_of_create_time = m.get('EndOfCreateTime')

        if m.get('KeyText') is not None:
            self.key_text = m.get('KeyText')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('StartOfCreateTime') is not None:
            self.start_of_create_time = m.get('StartOfCreateTime')

        if m.get('WorkflowId') is not None:
            self.workflow_id = m.get('WorkflowId')

        if m.get('WorkflowName') is not None:
            self.workflow_name = m.get('WorkflowName')

        return self

