# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListNotifyStrategiesRequest(DaraModel):
    def __init__(
        self,
        direction: str = None,
        enable: bool = None,
        max_results: int = None,
        next_token: str = None,
        notify_strategy_id: str = None,
        notify_strategy_ids: str = None,
        notify_strategy_name: str = None,
        order_by: str = None,
        workspace: str = None,
    ):
        # The sort order. Valid values:
        # 
        # - **asc**: Ascending order.
        # - **desc**: Descending order.
        self.direction = direction
        # Specifies whether the policy is enabled.
        self.enable = enable
        # The maximum number of results per page.
        self.max_results = max_results
        # The pagination token.
        self.next_token = next_token
        # The UUID of the notification policy.
        self.notify_strategy_id = notify_strategy_id
        # The list of notification policy IDs. The example shows only a single policy ID in string format. The current list processing logic does not use this field for filtering. To filter by ID, use notifyStrategyId.
        self.notify_strategy_ids = notify_strategy_ids
        # The policy name.
        self.notify_strategy_name = notify_strategy_name
        # The field by which to sort the results. Valid values:
        # - createTime
        # - updateTime
        # - enable
        self.order_by = order_by
        # The workspace name.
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

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.notify_strategy_id is not None:
            result['notifyStrategyId'] = self.notify_strategy_id

        if self.notify_strategy_ids is not None:
            result['notifyStrategyIds'] = self.notify_strategy_ids

        if self.notify_strategy_name is not None:
            result['notifyStrategyName'] = self.notify_strategy_name

        if self.order_by is not None:
            result['orderBy'] = self.order_by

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

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('notifyStrategyId') is not None:
            self.notify_strategy_id = m.get('notifyStrategyId')

        if m.get('notifyStrategyIds') is not None:
            self.notify_strategy_ids = m.get('notifyStrategyIds')

        if m.get('notifyStrategyName') is not None:
            self.notify_strategy_name = m.get('notifyStrategyName')

        if m.get('orderBy') is not None:
            self.order_by = m.get('orderBy')

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

