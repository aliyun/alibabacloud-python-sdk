# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendAIAgentSpeechRequest(DaraModel):
    def __init__(
        self,
        enable_interrupt: bool = None,
        instance_id: str = None,
        text: str = None,
        type: str = None,
    ):
        # Specifies whether this proactive broadcast can interrupt the current voice playback. Default value: true.
        self.enable_interrupt = enable_interrupt
        # The instance ID of the agent.
        # 
        # > InstanceId is the unique ID returned after an agent instance is successfully started. For the operations used to start an agent instance, see [StartAIAgentInstance](https://help.aliyun.com/document_detail/2846201.html) and [GenerateAIAgentCall](https://help.aliyun.com/document_detail/2846209.html).
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The text content to be broadcast. Different input types are supported based on the Type parameter. The length cannot exceed 1,024 characters.
        # 
        # This parameter is required.
        self.text = text
        # The input type. Valid values:
        # 
        # - Text: text input.
        # 
        # - AudioUrl: audio URL input.
        # 
        # Default value: Text.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_interrupt is not None:
            result['EnableInterrupt'] = self.enable_interrupt

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.text is not None:
            result['Text'] = self.text

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableInterrupt') is not None:
            self.enable_interrupt = m.get('EnableInterrupt')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

