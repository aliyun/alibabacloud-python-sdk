# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDashboardExecutionResultRequest(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        execution_id: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The unique identifier of the associated dashboard.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The query execution ID. This can be obtained from the `PinnedExecutionId` returned by `GetDashboard` when `IncludeContent=true`, or the `ExecutionId` returned by `ExecuteDashboardQueries`.
        # 
        # This parameter is required.
        self.execution_id = execution_id
        # The maximum number of result rows to return per page. Valid values: 1 to 500. Default value: 100.
        self.max_results = max_results
        # The `NextToken` (opaque pagination token) returned from the previous page. Do not specify this parameter for the first page query.
        self.next_token = next_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dashboard_id is not None:
            result['DashboardId'] = self.dashboard_id

        if self.execution_id is not None:
            result['ExecutionId'] = self.execution_id

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('ExecutionId') is not None:
            self.execution_id = m.get('ExecutionId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

