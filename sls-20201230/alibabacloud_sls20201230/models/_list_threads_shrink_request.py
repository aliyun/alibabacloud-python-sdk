# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListThreadsShrinkRequest(DaraModel):
    def __init__(
        self,
        filter_shrink: str = None,
        include_mission: bool = None,
        max_results: int = None,
        next_token: str = None,
        status: str = None,
        thread_id: str = None,
    ):
        # The list of filter conditions. You can filter threads by key-value pairs in the thread `attributes`, or by `title`, `status`, `workspace`, or `project`. Multiple conditions are combined with the logical AND operator.
        self.filter_shrink = filter_shrink
        # Specifies whether to include threads that are automatically created by missions.
        self.include_mission = include_mission
        # The maximum number of threads to return per page. Maximum value: 200.
        self.max_results = max_results
        # The pagination cursor. Pass the nextToken value returned in the previous response to retrieve the next page. You do not need to specify this parameter for the first query.
        self.next_token = next_token
        # Filters threads by status. The valid values are the same as the status values in the response, such as active.
        self.status = status
        # Filters threads by thread ID. Use this parameter to query a specific thread.
        self.thread_id = thread_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filter_shrink is not None:
            result['filter'] = self.filter_shrink

        if self.include_mission is not None:
            result['includeMission'] = self.include_mission

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.status is not None:
            result['status'] = self.status

        if self.thread_id is not None:
            result['threadId'] = self.thread_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('filter') is not None:
            self.filter_shrink = m.get('filter')

        if m.get('includeMission') is not None:
            self.include_mission = m.get('includeMission')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('threadId') is not None:
            self.thread_id = m.get('threadId')

        return self

