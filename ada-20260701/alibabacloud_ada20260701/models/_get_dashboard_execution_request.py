# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetDashboardExecutionRequest(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        execution_id: str = None,
    ):
        # The unique identifier of the dashboard.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The ID of the query execution returned by `ExecuteDashboardQueries`.
        # 
        # This parameter is required.
        self.execution_id = execution_id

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('ExecutionId') is not None:
            self.execution_id = m.get('ExecutionId')

        return self

