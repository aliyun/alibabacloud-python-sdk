# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnsConsumerResetOffsetRequest(DaraModel):
    def __init__(
        self,
        group_id: str = None,
        instance_id: str = None,
        reset_timestamp: int = None,
        topic: str = None,
        type: int = None,
    ):
        # The ID of the consumer group.
        # 
        # This parameter is required.
        self.group_id = group_id
        # The ID of the instance to which the group ID to be queried belongs.
        self.instance_id = instance_id
        # The timestamp to which the consumption offset is reset. This parameter takes effect only when **Type** is set to **1**. Unit: milliseconds.
        self.reset_timestamp = reset_timestamp
        # The topic for which the consumption offset is reset.
        # 
        # This parameter is required.
        self.topic = topic
        # The message clearing type. Valid values:
        # 
        # - **0**: clears all messages. When the consumer group consumes messages under this topic, it skips all currently accumulated (unconsumed) messages and starts consuming from the latest message sent after this point.
        #  
        #  This clearing method is invalid for messages for which the program returns "reconsumeLater", that is, messages that go through the retry process.
        # - **1**: clears messages to a specified time. Specify a point in time. Only messages sent after this point in time are consumed.
        #  
        #  The start and end times in the optional time range are respectively the production time of the earliest and latest messages stored in the topic. You cannot select a point in time beyond the optional time range.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.reset_timestamp is not None:
            result['ResetTimestamp'] = self.reset_timestamp

        if self.topic is not None:
            result['Topic'] = self.topic

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('ResetTimestamp') is not None:
            self.reset_timestamp = m.get('ResetTimestamp')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

