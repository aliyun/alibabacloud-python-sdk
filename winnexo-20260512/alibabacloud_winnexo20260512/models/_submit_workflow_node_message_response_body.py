# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitWorkflowNodeMessageResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        conversation_id: str = None,
        instance_id: str = None,
        message: str = None,
        node_id: str = None,
        queued: bool = None,
        request_id: str = None,
        user_message_id: str = None,
    ):
        # The business status code. A value of 200 indicates success.
        self.code = code
        # The existing session ID of the node.
        self.conversation_id = conversation_id
        # The current physical plan ID.
        self.instance_id = instance_id
        # The business status description.
        self.message = message
        # The workflow node key.
        self.node_id = node_id
        # Indicates whether the message is queued. You can continue to query the node details.
        self.queued = queued
        # The request tracking ID.
        self.request_id = request_id
        # The ID of the persisted user message.
        self.user_message_id = user_message_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.message is not None:
            result['message'] = self.message

        if self.node_id is not None:
            result['nodeId'] = self.node_id

        if self.queued is not None:
            result['queued'] = self.queued

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.user_message_id is not None:
            result['userMessageId'] = self.user_message_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('nodeId') is not None:
            self.node_id = m.get('nodeId')

        if m.get('queued') is not None:
            self.queued = m.get('queued')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('userMessageId') is not None:
            self.user_message_id = m.get('userMessageId')

        return self

