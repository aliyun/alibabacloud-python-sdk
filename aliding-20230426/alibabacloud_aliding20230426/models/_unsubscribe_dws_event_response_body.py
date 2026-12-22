# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aliding20230426 import models as main_models
from darabonba.model import DaraModel

class UnsubscribeDwsEventResponseBody(DaraModel):
    def __init__(
        self,
        cancelled_count: int = None,
        failed_count: int = None,
        items: List[main_models.UnsubscribeDwsEventResponseBodyItems] = None,
        remaining_active_count: int = None,
        request_id: str = None,
        state: str = None,
        subscription_id: str = None,
        total_count: int = None,
    ):
        self.cancelled_count = cancelled_count
        self.failed_count = failed_count
        self.items = items
        self.remaining_active_count = remaining_active_count
        self.request_id = request_id
        self.state = state
        self.subscription_id = subscription_id
        self.total_count = total_count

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
        if self.cancelled_count is not None:
            result['cancelledCount'] = self.cancelled_count

        if self.failed_count is not None:
            result['failedCount'] = self.failed_count

        result['items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['items'].append(k1.to_map() if k1 else None)

        if self.remaining_active_count is not None:
            result['remainingActiveCount'] = self.remaining_active_count

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.state is not None:
            result['state'] = self.state

        if self.subscription_id is not None:
            result['subscriptionId'] = self.subscription_id

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cancelledCount') is not None:
            self.cancelled_count = m.get('cancelledCount')

        if m.get('failedCount') is not None:
            self.failed_count = m.get('failedCount')

        self.items = []
        if m.get('items') is not None:
            for k1 in m.get('items'):
                temp_model = main_models.UnsubscribeDwsEventResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('remainingActiveCount') is not None:
            self.remaining_active_count = m.get('remainingActiveCount')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('state') is not None:
            self.state = m.get('state')

        if m.get('subscriptionId') is not None:
            self.subscription_id = m.get('subscriptionId')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class UnsubscribeDwsEventResponseBodyItems(DaraModel):
    def __init__(
        self,
        condition: main_models.UnsubscribeDwsEventResponseBodyItemsCondition = None,
        error_code: str = None,
        error_msg: str = None,
        filter_rule: str = None,
        success: bool = None,
    ):
        self.condition = condition
        self.error_code = error_code
        self.error_msg = error_msg
        self.filter_rule = filter_rule
        self.success = success

    def validate(self):
        if self.condition:
            self.condition.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.condition is not None:
            result['condition'] = self.condition.to_map()

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.filter_rule is not None:
            result['filterRule'] = self.filter_rule

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('condition') is not None:
            temp_model = main_models.UnsubscribeDwsEventResponseBodyItemsCondition()
            self.condition = temp_model.from_map(m.get('condition'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('filterRule') is not None:
            self.filter_rule = m.get('filterRule')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

class UnsubscribeDwsEventResponseBodyItemsCondition(DaraModel):
    def __init__(
        self,
        calendar_ids: List[str] = None,
        change_types: List[str] = None,
        open_conversation_id: str = None,
        resource_id: str = None,
        resource_type: str = None,
        role_types: List[str] = None,
        target_user_id: str = None,
    ):
        self.calendar_ids = calendar_ids
        self.change_types = change_types
        self.open_conversation_id = open_conversation_id
        self.resource_id = resource_id
        self.resource_type = resource_type
        self.role_types = role_types
        self.target_user_id = target_user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.calendar_ids is not None:
            result['calendarIds'] = self.calendar_ids

        if self.change_types is not None:
            result['changeTypes'] = self.change_types

        if self.open_conversation_id is not None:
            result['openConversationId'] = self.open_conversation_id

        if self.resource_id is not None:
            result['resourceId'] = self.resource_id

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        if self.role_types is not None:
            result['roleTypes'] = self.role_types

        if self.target_user_id is not None:
            result['targetUserId'] = self.target_user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('calendarIds') is not None:
            self.calendar_ids = m.get('calendarIds')

        if m.get('changeTypes') is not None:
            self.change_types = m.get('changeTypes')

        if m.get('openConversationId') is not None:
            self.open_conversation_id = m.get('openConversationId')

        if m.get('resourceId') is not None:
            self.resource_id = m.get('resourceId')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('roleTypes') is not None:
            self.role_types = m.get('roleTypes')

        if m.get('targetUserId') is not None:
            self.target_user_id = m.get('targetUserId')

        return self

