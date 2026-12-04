# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class ListAgentUsageMessagesResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAgentUsageMessagesResponseBodyData = None,
        request_id: str = None,
    ):
        # The settled message usage for the specified conversation. The usage type can be free, postpay, included, or mixed.
        self.data = data
        # The unique identifier of the API request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.ListAgentUsageMessagesResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAgentUsageMessagesResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListAgentUsageMessagesResponseBodyDataItems] = None,
        next_cursor: str = None,
    ):
        # The settled message usage records on the current page.
        self.items = items
        # The cursor for the next page. This parameter is empty when the end of the list is reached.
        self.next_cursor = next_cursor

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
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.next_cursor is not None:
            result['NextCursor'] = self.next_cursor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListAgentUsageMessagesResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('NextCursor') is not None:
            self.next_cursor = m.get('NextCursor')

        return self

class ListAgentUsageMessagesResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        channel_id: str = None,
        flow_id: str = None,
        last_used_at: str = None,
        message_id: str = None,
        models: List[str] = None,
        source: str = None,
        total_credits: str = None,
        usage_type: str = None,
    ):
        # The UUID of the associated instant messaging (IM) channel. This parameter can be empty if there is no associated IM channel or if the channel is invisible to the caller.
        self.channel_id = channel_id
        # The ID of the associated flow. This parameter can be empty if no visible association exists.
        self.flow_id = flow_id
        # The execution completion time corresponding to the most recent usage settlement for the record. The time is recorded in UTC, with the date and time separated by T. Fractional seconds are allowed, and the time zone suffix is omitted.
        self.last_used_at = last_used_at
        # The UUID of the message that generated the usage.
        self.message_id = message_id
        # The list of model IDs that generated the usage.
        self.models = models
        # The message source. A value of chat indicates a regular conversation, im indicates instant messaging, and scheduled_task indicates a scheduled task.
        self.source = source
        # The settled usage for the record, in credits, rounded to one decimal place.
        self.total_credits = total_credits
        # The usage type. A value of free indicates free quota, postpay indicates pay-as-you-go, included indicates usage within a plan, and mixed indicates a combination of multiple usage types.
        self.usage_type = usage_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.channel_id is not None:
            result['ChannelId'] = self.channel_id

        if self.flow_id is not None:
            result['FlowId'] = self.flow_id

        if self.last_used_at is not None:
            result['LastUsedAt'] = self.last_used_at

        if self.message_id is not None:
            result['MessageId'] = self.message_id

        if self.models is not None:
            result['Models'] = self.models

        if self.source is not None:
            result['Source'] = self.source

        if self.total_credits is not None:
            result['TotalCredits'] = self.total_credits

        if self.usage_type is not None:
            result['UsageType'] = self.usage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('FlowId') is not None:
            self.flow_id = m.get('FlowId')

        if m.get('LastUsedAt') is not None:
            self.last_used_at = m.get('LastUsedAt')

        if m.get('MessageId') is not None:
            self.message_id = m.get('MessageId')

        if m.get('Models') is not None:
            self.models = m.get('Models')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('TotalCredits') is not None:
            self.total_credits = m.get('TotalCredits')

        if m.get('UsageType') is not None:
            self.usage_type = m.get('UsageType')

        return self

