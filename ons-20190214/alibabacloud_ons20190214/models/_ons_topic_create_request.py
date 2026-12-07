# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class OnsTopicCreateRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        message_type: int = None,
        remark: str = None,
        topic: str = None,
    ):
        # The ID of the instance where the topic resides.
        self.instance_id = instance_id
        # The message type. Valid values:
        # 
        # - **0**: Normal message
        # 
        # - **1**: Partitionally ordered message
        # 
        # - **4**: Transactional message
        # 
        # - **5**: Scheduled and delayed message
        # 
        # For more information, see [Message types](https://help.aliyun.com/document_detail/155952.html).
        # 
        # This parameter is required.
        self.message_type = message_type
        # The description of the topic.
        self.remark = remark
        # The name of the topic to create. The name must meet the following requirements:
        # 
        # - The name must be 3 to 64 characters long. It can contain only letters, digits, hyphens (-), and underscores (_).
        # 
        # - The name cannot start with CID or GID. These prefixes are reserved for group IDs.
        # 
        # - If the instance has a namespace, the topic name must be unique within the instance. The name cannot match an existing topic name or group ID in the same instance. However, topic names can be reused across different instances. For example, a topic in instance A can have the same name as a topic in instance B.
        # 
        # - If the instance does not have a namespace, the topic name must be globally unique across all instances and regions. The name cannot match any existing topic name or group ID.
        # 
        # > To check if an instance has a namespace, go to the **Instance Details** page in the ApsaraMQ for RocketMQ console. The information is in the **Basic Information** section.
        # 
        # This parameter is required.
        self.topic = topic

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.message_type is not None:
            result['MessageType'] = self.message_type

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.topic is not None:
            result['Topic'] = self.topic

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('MessageType') is not None:
            self.message_type = m.get('MessageType')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('Topic') is not None:
            self.topic = m.get('Topic')

        return self

