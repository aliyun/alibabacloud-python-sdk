# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aliding20230426 import models as main_models
from darabonba.model import DaraModel

class SubscribeDwsEventRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        event_key: str = None,
        filter_conditions: List[main_models.SubscribeDwsEventRequestFilterConditions] = None,
        user_id: str = None,
    ):
        self.client_token = client_token
        # This parameter is required.
        self.event_key = event_key
        self.filter_conditions = filter_conditions
        # This parameter is required.
        self.user_id = user_id

    def validate(self):
        if self.filter_conditions:
            for v1 in self.filter_conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['clientToken'] = self.client_token

        if self.event_key is not None:
            result['eventKey'] = self.event_key

        result['filterConditions'] = []
        if self.filter_conditions is not None:
            for k1 in self.filter_conditions:
                result['filterConditions'].append(k1.to_map() if k1 else None)

        if self.user_id is not None:
            result['userId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clientToken') is not None:
            self.client_token = m.get('clientToken')

        if m.get('eventKey') is not None:
            self.event_key = m.get('eventKey')

        self.filter_conditions = []
        if m.get('filterConditions') is not None:
            for k1 in m.get('filterConditions'):
                temp_model = main_models.SubscribeDwsEventRequestFilterConditions()
                self.filter_conditions.append(temp_model.from_map(k1))

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        return self

class SubscribeDwsEventRequestFilterConditions(DaraModel):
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

