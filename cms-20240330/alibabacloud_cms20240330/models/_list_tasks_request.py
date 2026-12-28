# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListTasksRequest(DaraModel):
    def __init__(
        self,
        blueprint_id: str = None,
        end_time: int = None,
        max_results: int = None,
        next_token: str = None,
        start_time: int = None,
        status: str = None,
    ):
        # The ID of the blueprint used to filter tasks. Specify the ID of a blueprint in the mission to query the execution tasks of the blueprint.
        self.blueprint_id = blueprint_id
        # The upper limit of the task trigger time, inclusive. Use a UNIX timestamp in milliseconds. You can set the upper limit separately. When specified together with startTime, the value must be greater than or equal to startTime.
        self.end_time = end_time
        # The maximum number of tasks to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination token. You can leave this parameter empty when you query the first page. To query the next page, pass the nextToken value returned in the previous response as is.
        self.next_token = next_token
        # The lower limit of the task trigger time, inclusive. Use a UNIX timestamp in milliseconds. When you set a positive lower limit, you must also specify an endTime that is greater than or equal to it.
        self.start_time = start_time
        # The single status used to filter tasks. Common values include `ready` (pending), `running` (running), `completed` (completed), `failed` (failed), `cancelled` (cancelled), `timeout` (timed out), and `suspended` (suspended).
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.blueprint_id is not None:
            result['blueprintId'] = self.blueprint_id

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('blueprintId') is not None:
            self.blueprint_id = m.get('blueprintId')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

