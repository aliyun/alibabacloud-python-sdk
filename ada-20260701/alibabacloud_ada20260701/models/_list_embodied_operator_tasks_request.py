# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEmbodiedOperatorTasksRequest(DaraModel):
    def __init__(
        self,
        keyword: str = None,
        max_results: int = None,
        next_token: str = None,
        operator_id: str = None,
        statuses: str = None,
    ):
        # Optional. Matches the prefix of the task name, task or operator ID, Chinese display name of the operator, or visible dataset name. The match is case-insensitive. The length is 1 to 255 characters. Omit this parameter if filtering is not required.
        self.keyword = keyword
        # Optional. The maximum number of entries to return per page. Default value: `20`. If you pass `0`, the default value is used. If the value is greater than `100`, it is processed as `100`.
        self.max_results = max_results
        # Optional. The NextToken returned from the previous page. It is bound to the current filter conditions. You can adjust MaxResults for subsequent pages. If you change the filter conditions, you must omit this parameter to restart pagination.
        self.next_token = next_token
        # Optional. Filters tasks for a specified operator exactly. If not provided, tasks for all operators are returned. The filter is executed before pagination, and the same filter conditions must be maintained for subsequent pages.
        self.operator_id = operator_id
        # Optional. A comma-separated list of lowercase status values. Valid values: `accepted`, `submitting`, `queued`, `running`, `cancelling`, `succeeded`, `failed`, `cancelled`, and `unknown`. Only matched records are returned. Omit this parameter if filtering is not required. Empty strings are not accepted. Invalid values return a `400 InvalidParameter` error.
        self.statuses = statuses

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.keyword is not None:
            result['Keyword'] = self.keyword

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.operator_id is not None:
            result['OperatorId'] = self.operator_id

        if self.statuses is not None:
            result['Statuses'] = self.statuses

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Keyword') is not None:
            self.keyword = m.get('Keyword')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OperatorId') is not None:
            self.operator_id = m.get('OperatorId')

        if m.get('Statuses') is not None:
            self.statuses = m.get('Statuses')

        return self

