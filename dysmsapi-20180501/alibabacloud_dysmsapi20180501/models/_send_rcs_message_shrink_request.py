# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SendRcsMessageShrinkRequest(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        content_shrink: str = None,
        extra: str = None,
        recipient: str = None,
    ):
        self.agent_id = agent_id
        self.content_shrink = content_shrink
        self.extra = extra
        self.recipient = recipient

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.content_shrink is not None:
            result['Content'] = self.content_shrink

        if self.extra is not None:
            result['Extra'] = self.extra

        if self.recipient is not None:
            result['Recipient'] = self.recipient

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('Content') is not None:
            self.content_shrink = m.get('Content')

        if m.get('Extra') is not None:
            self.extra = m.get('Extra')

        if m.get('Recipient') is not None:
            self.recipient = m.get('Recipient')

        return self

