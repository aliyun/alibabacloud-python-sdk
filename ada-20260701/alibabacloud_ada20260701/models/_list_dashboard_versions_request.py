# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListDashboardVersionsRequest(DaraModel):
    def __init__(
        self,
        dashboard_id: str = None,
        max_results: int = None,
        next_token: str = None,
    ):
        # The unique identifier of the target dashboard.
        # 
        # This parameter is required.
        self.dashboard_id = dashboard_id
        # The maximum number of versions to return per page. Valid values: 1 to 100. Default value: 20.
        self.max_results = max_results
        # The pagination token returned from the previous page. This opaque token is used to retrieve earlier versions. Do not specify this parameter when querying the first page.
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

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DashboardId') is not None:
            self.dashboard_id = m.get('DashboardId')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        return self

