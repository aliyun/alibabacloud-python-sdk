# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEvaluationTasksRequest(DaraModel):
    def __init__(
        self,
        channel: str = None,
        data_type: str = None,
        max_results: int = None,
        next_token: str = None,
        status: str = None,
        tags: str = None,
        task_mode: str = None,
        task_name: str = None,
        workspace: str = None,
    ):
        # The channel parameter used when querying evaluation tasks, passed as a string.
        self.channel = channel
        # The data source type used to filter evaluation tasks, such as application call traces.
        self.data_type = data_type
        # The maximum number of evaluation tasks to return per page.
        self.max_results = max_results
        # The pagination token returned in the previous response to query the next page.
        self.next_token = next_token
        # The current status used to filter evaluation tasks, such as running.
        self.status = status
        # The tags used to filter evaluation tasks. Passed as a string, with the example using JSON object text. URL encoding is handled by the client when required.
        self.tags = tags
        # The execution mode used to filter evaluation tasks.
        self.task_mode = task_mode
        # The task name used to filter evaluation tasks.
        self.task_name = task_name
        # The name of the workspace to which the evaluation tasks to be queried belong.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel is not None:
            result['channel'] = self.channel

        if self.data_type is not None:
            result['dataType'] = self.data_type

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.status is not None:
            result['status'] = self.status

        if self.tags is not None:
            result['tags'] = self.tags

        if self.task_mode is not None:
            result['taskMode'] = self.task_mode

        if self.task_name is not None:
            result['taskName'] = self.task_name

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('channel') is not None:
            self.channel = m.get('channel')

        if m.get('dataType') is not None:
            self.data_type = m.get('dataType')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tags') is not None:
            self.tags = m.get('tags')

        if m.get('taskMode') is not None:
            self.task_mode = m.get('taskMode')

        if m.get('taskName') is not None:
            self.task_name = m.get('taskName')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

