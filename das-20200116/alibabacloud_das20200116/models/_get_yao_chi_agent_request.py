# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetYaoChiAgentRequest(DaraModel):
    def __init__(
        self,
        extra_info: str = None,
        image_keys: str = None,
        last_event_id: int = None,
        messages: str = None,
        protocol: str = None,
        query: str = None,
        resume: str = None,
        session_id: str = None,
        source: str = None,
    ):
        # Optional. The additional information in JSON string format.
        self.extra_info = extra_info
        # Optional. Required for multimodal interaction. The resource paths for multimodal resources, such as OSS paths. Separate multiple paths with commas (,).
        self.image_keys = image_keys
        # The sequence number of the last event received by the client during a reconnection. The value must be a non-negative integer. You must include the original SessionId and QueryId, and keep the original request content unchanged.
        self.last_event_id = last_event_id
        # The JSON string of the AG-UI message array. Each message contains an id and a role, and the array must contain at least one valid user message. This parameter is used only when Protocol is set to agui and is mutually exclusive with Query and Resume.
        self.messages = messages
        # The conversation protocol. If omitted, the original protocol is used. To use AG-UI, set this parameter to agui for every request.
        self.protocol = protocol
        # The natural language description of the query.
        self.query = query
        # The JSON string of the AG-UI array for resuming an interaction. Pass the original SessionId, use the interruptId returned by the interrupt event, and specify the payload based on the interaction type. This parameter is mutually exclusive with Query and Messages.
        self.resume = resume
        # Optional. The session ID in UUID format. If this parameter is not specified, a new session is created. To maintain context in a conversation, use the same session ID.
        self.session_id = session_id
        # Optional. The source cloud service. Specifies the cloud service to which the query belongs. Default value: yaochi.
        self.source = source

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.extra_info is not None:
            result['ExtraInfo'] = self.extra_info

        if self.image_keys is not None:
            result['ImageKeys'] = self.image_keys

        if self.last_event_id is not None:
            result['LastEventId'] = self.last_event_id

        if self.messages is not None:
            result['Messages'] = self.messages

        if self.protocol is not None:
            result['Protocol'] = self.protocol

        if self.query is not None:
            result['Query'] = self.query

        if self.resume is not None:
            result['Resume'] = self.resume

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        if self.source is not None:
            result['Source'] = self.source

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExtraInfo') is not None:
            self.extra_info = m.get('ExtraInfo')

        if m.get('ImageKeys') is not None:
            self.image_keys = m.get('ImageKeys')

        if m.get('LastEventId') is not None:
            self.last_event_id = m.get('LastEventId')

        if m.get('Messages') is not None:
            self.messages = m.get('Messages')

        if m.get('Protocol') is not None:
            self.protocol = m.get('Protocol')

        if m.get('Query') is not None:
            self.query = m.get('Query')

        if m.get('Resume') is not None:
            self.resume = m.get('Resume')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        if m.get('Source') is not None:
            self.source = m.get('Source')

        return self

