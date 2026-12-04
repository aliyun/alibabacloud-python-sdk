# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class GetConversationsResponseBody(DaraModel):
    def __init__(
        self,
        data: List[main_models.GetConversationsResponseBodyData] = None,
        has_more: str = None,
        limit: int = None,
        request_id: str = None,
    ):
        # The request result.
        self.data = data
        # Indicates whether more pages exist.
        self.has_more = has_more
        # The Settings for the number of entries per page during paging in a paged query. Valid values: 1 to 100. Default value: 100.
        self.limit = limit
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            for v1 in self.data:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Data'] = []
        if self.data is not None:
            for k1 in self.data:
                result['Data'].append(k1.to_map() if k1 else None)

        if self.has_more is not None:
            result['HasMore'] = self.has_more

        if self.limit is not None:
            result['Limit'] = self.limit

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.data = []
        if m.get('Data') is not None:
            for k1 in m.get('Data'):
                temp_model = main_models.GetConversationsResponseBodyData()
                self.data.append(temp_model.from_map(k1))

        if m.get('HasMore') is not None:
            self.has_more = m.get('HasMore')

        if m.get('Limit') is not None:
            self.limit = m.get('Limit')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetConversationsResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        id: str = None,
        introduction: str = None,
        is_running: bool = None,
        name: str = None,
        scheduled_message_id: str = None,
        scheduled_trigger_type: str = None,
        status: str = None,
        updated_at: str = None,
    ):
        # The creation time.
        self.created_at = created_at
        # The ID of the historical conversation.
        self.id = id
        # The conversation introduction.
        self.introduction = introduction
        # The running status of the session.
        self.is_running = is_running
        # The name of the historical conversation.
        self.name = name
        # The ID of the message that first triggered the scheduled task. This parameter is returned only when a scheduled task is specified.
        self.scheduled_message_id = scheduled_message_id
        # The trigger type of the first run of the scheduled task. This parameter is returned only when the task run record provides a trigger type.
        self.scheduled_trigger_type = scheduled_trigger_type
        # The session status.
        self.status = status
        # The update time.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.id is not None:
            result['Id'] = self.id

        if self.introduction is not None:
            result['Introduction'] = self.introduction

        if self.is_running is not None:
            result['IsRunning'] = self.is_running

        if self.name is not None:
            result['Name'] = self.name

        if self.scheduled_message_id is not None:
            result['ScheduledMessageId'] = self.scheduled_message_id

        if self.scheduled_trigger_type is not None:
            result['ScheduledTriggerType'] = self.scheduled_trigger_type

        if self.status is not None:
            result['Status'] = self.status

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Introduction') is not None:
            self.introduction = m.get('Introduction')

        if m.get('IsRunning') is not None:
            self.is_running = m.get('IsRunning')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ScheduledMessageId') is not None:
            self.scheduled_message_id = m.get('ScheduledMessageId')

        if m.get('ScheduledTriggerType') is not None:
            self.scheduled_trigger_type = m.get('ScheduledTriggerType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

