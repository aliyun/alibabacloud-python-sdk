# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSubscriptionAndNotifyStrategiesRequest(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        name: str = None,
        next_token: str = None,
        order_by: str = None,
        order_desc: str = None,
        workspace: str = None,
    ):
        # The maximum number of entries to return per page. If you do not specify this parameter or specify a value less than or equal to 0, the default value 20 is used. If you specify a value greater than 100, the value 100 is used.
        self.max_results = max_results
        # The search keyword for the subscription and notification policy name. Fuzzy matching is supported.
        self.name = name
        # The pagination token. This parameter is optional when you query the first page. To query the next page, pass the `nextToken` value returned in the previous response.
        self.next_token = next_token
        # The field used to sort the results. `createTime` sorts the results by creation time, and `updateTime` sorts the results by update time. If this parameter is not specified, the results are sorted by creation time.
        self.order_by = order_by
        # The sort order. `asc` indicates ascending order, and `desc` indicates descending order. If this parameter is not specified, the results are sorted in descending order.
        self.order_desc = order_desc
        # The identifier of the workspace.
        # 
        # This parameter is required.
        self.workspace = workspace

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.name is not None:
            result['name'] = self.name

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.order_by is not None:
            result['orderBy'] = self.order_by

        if self.order_desc is not None:
            result['orderDesc'] = self.order_desc

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')

        if m.get('orderDesc') is not None:
            self.order_desc = m.get('orderDesc')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

