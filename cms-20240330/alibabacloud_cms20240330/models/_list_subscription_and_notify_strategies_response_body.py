# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class ListSubscriptionAndNotifyStrategiesResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        subscription_and_notify_strategy_list: List[main_models.SubscriptionAndNotifyStrategyForListView] = None,
        total_count: int = None,
    ):
        # The maximum number of entries returned in the current request.
        self.max_results = max_results
        # The pagination token used to query the next page. To query the next page, pass this value as the `nextToken` parameter in the next request. If an empty string is returned, no more pages are available.
        self.next_token = next_token
        # Id of the request
        self.request_id = request_id
        # The list of subscription and notification policies returned on the current page.
        self.subscription_and_notify_strategy_list = subscription_and_notify_strategy_list
        # The total number of entries. The actual total number is returned on the first page, and -1 is returned on subsequent pages.
        self.total_count = total_count

    def validate(self):
        if self.subscription_and_notify_strategy_list:
            for v1 in self.subscription_and_notify_strategy_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['subscriptionAndNotifyStrategyList'] = []
        if self.subscription_and_notify_strategy_list is not None:
            for k1 in self.subscription_and_notify_strategy_list:
                result['subscriptionAndNotifyStrategyList'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.subscription_and_notify_strategy_list = []
        if m.get('subscriptionAndNotifyStrategyList') is not None:
            for k1 in m.get('subscriptionAndNotifyStrategyList'):
                temp_model = main_models.SubscriptionAndNotifyStrategyForListView()
                self.subscription_and_notify_strategy_list.append(temp_model.from_map(k1))

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

