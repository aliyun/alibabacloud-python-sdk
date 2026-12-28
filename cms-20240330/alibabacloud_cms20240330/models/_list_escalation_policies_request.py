# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListEscalationPoliciesRequest(DaraModel):
    def __init__(
        self,
        direction: str = None,
        enable: bool = None,
        max_results: int = None,
        name: str = None,
        next_token: str = None,
        order_by: str = None,
        uuid: str = None,
        workspace: str = None,
    ):
        # The sort order. Valid values: asc for ascending order and desc for descending order. If this parameter is not specified, the results are sorted in descending order.
        self.direction = direction
        # Filters the results by the enabling status of the policy. A value of true indicates that the policy is enabled, and a value of false indicates that the policy is disabled. If this parameter is not specified, the policies are not filtered by enabling status.
        self.enable = enable
        # The maximum number of policies to return per request. Default value: 20. If you specify a non-positive number, the value 20 is used. If you specify a number greater than 100, the value 100 is used.
        self.max_results = max_results
        # Filters the alert escalation policies by name using fuzzy match.
        self.name = name
        # The pagination token. You can leave this parameter empty for the first query. To query the next page, pass the nextToken value returned in the previous response.
        self.next_token = next_token
        # The field by which to sort the results. Valid values: createTime for creation time, updateTime for update time, and enable for enabling status. If this parameter is not specified, the results are sorted by creation time.
        self.order_by = order_by
        # The ID of the alert escalation policy. Filters the alert escalation policies by ID using exact match.
        self.uuid = uuid
        # The name of the workspace to query.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['direction'] = self.direction

        if self.enable is not None:
            result['enable'] = self.enable

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.name is not None:
            result['name'] = self.name

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.order_by is not None:
            result['orderBy'] = self.order_by

        if self.uuid is not None:
            result['uuid'] = self.uuid

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('direction') is not None:
            self.direction = m.get('direction')

        if m.get('enable') is not None:
            self.enable = m.get('enable')

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')

        if m.get('uuid') is not None:
            self.uuid = m.get('uuid')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

