# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListApprovalsRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        status_filter: str = None,
        view_type: str = None,
    ):
        # The maximum number of approvals to return per page. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The pagination token. Omit this parameter for the first query. For subsequent queries, pass the NextToken value returned from the previous page as is. If you change the region, account, caller principal, query view, or status filter, restart the query from the first page. The example is desensitized.
        self.next_token = next_token
        # The status filter for approvals. If you omit this parameter, approvals of all statuses are queried. Valid values:
        # - PENDING: The approval is pending.
        # - APPROVED: The approval has been approved.
        # - REJECTED: The approval has been rejected.
        # - RECALLED: The approval has been recalled.
        # - EXPIRED: The approval has expired.
        self.status_filter = status_filter
        # The query view. Valid values:
        # - MyApprovals: Queries approvals initiated by the current principal.
        # - MyAssignedApprovals: Queries approvals assigned to the current principal.
        # - AllApprovals: Queries all approvals of the current tenant. Requires appropriate permissions.
        # 
        # This parameter is required.
        self.view_type = view_type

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

        if self.status_filter is not None:
            result['StatusFilter'] = self.status_filter

        if self.view_type is not None:
            result['ViewType'] = self.view_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('StatusFilter') is not None:
            self.status_filter = m.get('StatusFilter')

        if m.get('ViewType') is not None:
            self.view_type = m.get('ViewType')

        return self

