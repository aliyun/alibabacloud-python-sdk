# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rdsai20250507 import models as main_models
from darabonba.model import DaraModel

class ListAgentUsageConversationsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.ListAgentUsageConversationsResponseBodyData = None,
        request_id: str = None,
    ):
        # The settled usage. Intelligent O&M records are aggregated by TaskId, while records from other sources are aggregated by session. The usage type can be free, postpay, included, or mixed.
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
            temp_model = main_models.ListAgentUsageConversationsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class ListAgentUsageConversationsResponseBodyData(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListAgentUsageConversationsResponseBodyDataItems] = None,
        next_cursor: str = None,
        total_count: int = None,
    ):
        # The session, inspection, or alert analysis usage records on the current page.
        self.items = items
        # The cursor for the next page. This field is empty when the end of the list is reached.
        self.next_cursor = next_cursor
        # The total number of sessions and tasks that meet the filter conditions. Intelligent O&M records are aggregated by executed tasks, while records from other sources are aggregated by session. The total count is not affected by the page size or cursor.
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
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.next_cursor is not None:
            result['NextCursor'] = self.next_cursor

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListAgentUsageConversationsResponseBodyDataItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('NextCursor') is not None:
            self.next_cursor = m.get('NextCursor')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListAgentUsageConversationsResponseBodyDataItems(DaraModel):
    def __init__(
        self,
        alert_time: str = None,
        channel_id: str = None,
        channel_type: str = None,
        conversation_id: str = None,
        flow_id: str = None,
        is_deleted: bool = None,
        last_used_at: str = None,
        models: List[str] = None,
        name: str = None,
        record_type: str = None,
        schedule_id: str = None,
        schedule_name: str = None,
        scheduled_id: str = None,
        source: str = None,
        started_at: str = None,
        task_id: str = None,
        total_credits: str = None,
        usage_type: str = None,
    ):
        # The time when the alert occurred, in UTC ISO 8601 format. You can use this time to set the filter range for alert records.
        self.alert_time = alert_time
        # The UUID of the associated IM channel. This field can be empty if there is no associated IM channel or if the channel is invisible to the caller.
        self.channel_id = channel_id
        # The type of the visible IM channel. Valid values: dingtalk (DingTalk), feishu (Lark), and wechat (WeCom). This field is empty when the type is unknown.
        self.channel_type = channel_type
        # The UUID of the session. Inspection or alert analysis records are identified by TaskId.
        self.conversation_id = conversation_id
        # The ID of the associated connection flow. This field can be empty when there is no visible association.
        self.flow_id = flow_id
        # Indicates whether the associated scheduled task or IM channel is deleted. If deleted, you can still view the usage details, but the related redirect fields are empty. This field is not returned for other sources or when the association is missing.
        self.is_deleted = is_deleted
        # The execution completion time corresponding to the most recent usage settlement for this record. The time is recorded in UTC, with the date and time separated by T. Fractional seconds are allowed, and the time zone suffix is omitted.
        self.last_used_at = last_used_at
        # The list of model IDs that generated the usage.
        self.models = models
        # The session title or the display name of the inspection or alert analysis record.
        self.name = name
        # The execution type of intelligent O&M. Valid values: inspection and alert. This field is empty for session records.
        self.record_type = record_type
        # The ID of the scheduled task associated with the current session. You can use this ID together with ConversationId to open the task run records.
        self.schedule_id = schedule_id
        # The name of the scheduled task. This field is returned only for scheduled task sessions and when the task is associated with the same Alibaba Cloud account and application.
        self.schedule_name = schedule_name
        # The ID of the scheduled inspection plan. You can use this ID to access the inspection report list of the plan. This field is empty for manual inspections.
        self.scheduled_id = scheduled_id
        # The usage source. A value of chat indicates a normal conversation, im indicates an IM channel, scheduled_task indicates a scheduled task, and ai_post indicates inspection or alert analysis.
        self.source = source
        # The time when the inspection record was generated, in UTC ISO 8601 format. You can use this time to locate the inspection report.
        self.started_at = started_at
        # The ID of the task executed by intelligent O&M.
        self.task_id = task_id
        # The settled usage for this record, in credits, rounded to one decimal place.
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
        if self.alert_time is not None:
            result['AlertTime'] = self.alert_time

        if self.channel_id is not None:
            result['ChannelId'] = self.channel_id

        if self.channel_type is not None:
            result['ChannelType'] = self.channel_type

        if self.conversation_id is not None:
            result['ConversationId'] = self.conversation_id

        if self.flow_id is not None:
            result['FlowId'] = self.flow_id

        if self.is_deleted is not None:
            result['IsDeleted'] = self.is_deleted

        if self.last_used_at is not None:
            result['LastUsedAt'] = self.last_used_at

        if self.models is not None:
            result['Models'] = self.models

        if self.name is not None:
            result['Name'] = self.name

        if self.record_type is not None:
            result['RecordType'] = self.record_type

        if self.schedule_id is not None:
            result['ScheduleId'] = self.schedule_id

        if self.schedule_name is not None:
            result['ScheduleName'] = self.schedule_name

        if self.scheduled_id is not None:
            result['ScheduledId'] = self.scheduled_id

        if self.source is not None:
            result['Source'] = self.source

        if self.started_at is not None:
            result['StartedAt'] = self.started_at

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.total_credits is not None:
            result['TotalCredits'] = self.total_credits

        if self.usage_type is not None:
            result['UsageType'] = self.usage_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlertTime') is not None:
            self.alert_time = m.get('AlertTime')

        if m.get('ChannelId') is not None:
            self.channel_id = m.get('ChannelId')

        if m.get('ChannelType') is not None:
            self.channel_type = m.get('ChannelType')

        if m.get('ConversationId') is not None:
            self.conversation_id = m.get('ConversationId')

        if m.get('FlowId') is not None:
            self.flow_id = m.get('FlowId')

        if m.get('IsDeleted') is not None:
            self.is_deleted = m.get('IsDeleted')

        if m.get('LastUsedAt') is not None:
            self.last_used_at = m.get('LastUsedAt')

        if m.get('Models') is not None:
            self.models = m.get('Models')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('RecordType') is not None:
            self.record_type = m.get('RecordType')

        if m.get('ScheduleId') is not None:
            self.schedule_id = m.get('ScheduleId')

        if m.get('ScheduleName') is not None:
            self.schedule_name = m.get('ScheduleName')

        if m.get('ScheduledId') is not None:
            self.scheduled_id = m.get('ScheduledId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        if m.get('StartedAt') is not None:
            self.started_at = m.get('StartedAt')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TotalCredits') is not None:
            self.total_credits = m.get('TotalCredits')

        if m.get('UsageType') is not None:
            self.usage_type = m.get('UsageType')

        return self

