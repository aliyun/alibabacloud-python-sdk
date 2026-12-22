# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aliding20230426 import models as main_models
from darabonba.model import DaraModel

class GetDwsEventSubscriptionResponseBody(DaraModel):
    def __init__(
        self,
        active_item_count: int = None,
        event_key: str = None,
        gmt_create: int = None,
        gmt_modified: int = None,
        items: List[main_models.GetDwsEventSubscriptionResponseBodyItems] = None,
        request_id: str = None,
        state: str = None,
        subscription_id: str = None,
        total_item_count: int = None,
        user_id: str = None,
    ):
        self.active_item_count = active_item_count
        self.event_key = event_key
        self.gmt_create = gmt_create
        self.gmt_modified = gmt_modified
        self.items = items
        self.request_id = request_id
        self.state = state
        self.subscription_id = subscription_id
        self.total_item_count = total_item_count
        self.user_id = user_id

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.active_item_count is not None:
            result['activeItemCount'] = self.active_item_count

        if self.event_key is not None:
            result['eventKey'] = self.event_key

        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.state is not None:
            result['state'] = self.state

        if self.subscription_id is not None:
            result['subscriptionId'] = self.subscription_id

        if self.total_item_count is not None:
            result['totalItemCount'] = self.total_item_count

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('activeItemCount') is not None:
            self.active_item_count = m.get('activeItemCount')

        if m.get('eventKey') is not None:
            self.event_key = m.get('eventKey')

        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.GetDwsEventSubscriptionResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('subscriptionId') is not None:
            self.subscription_id = m.get('subscriptionId')

        if m.get('totalItemCount') is not None:
            self.total_item_count = m.get('totalItemCount')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class GetDwsEventSubscriptionResponseBodyItems(DaraModel):
    def __init__(
        self,
        cancel_reason: str = None,
        filter_rule: str = None,
        gmt_create: int = None,
        gmt_modified: int = None,
        state: str = None,
    ):
        self.cancel_reason = cancel_reason
        self.filter_rule = filter_rule
        self.gmt_create = gmt_create
        self.gmt_modified = gmt_modified
        self.state = state

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cancel_reason is not None:
            result['cancelReason'] = self.cancel_reason

        if self.filter_rule is not None:
            result['filterRule'] = self.filter_rule

        if self.gmt_create is not None:
            result['gmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['gmtModified'] = self.gmt_modified

        if self.state is not None:
            result['state'] = self.state

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cancelReason') is not None:
            self.cancel_reason = m.get('cancelReason')

        if m.get('filterRule') is not None:
            self.filter_rule = m.get('filterRule')

        if m.get('gmtCreate') is not None:
            self.gmt_create = m.get('gmtCreate')

        if m.get('gmtModified') is not None:
            self.gmt_modified = m.get('gmtModified')

        if m.get('state') is not None:
            self.state = m.get('state')

        return self

