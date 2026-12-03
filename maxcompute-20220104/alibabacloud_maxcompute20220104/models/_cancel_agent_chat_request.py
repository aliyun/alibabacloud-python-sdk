# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CancelAgentChatRequest(DaraModel):
    def __init__(
        self,
        agent_type: str = None,
        conversation_id: str = None,
        expected_turn_id: str = None,
    ):
        # The agent type. Valid values: MaxAgent (default, MaxCompute intelligent assistant) and DataAgent (data analytics agent).
        self.agent_type = agent_type
        # The ID of the conversation to stop.
        self.conversation_id = conversation_id
        # The ID of the turn to cancel, which can be up to 128 characters in length. If you specify this parameter, only the run corresponding to this turn is canceled. This prevents accidental cancellation of newly initiated turns in the same conversation. If you do not specify this parameter, the current active run is canceled.
        self.expected_turn_id = expected_turn_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_type is not None:
            result['agentType'] = self.agent_type

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.expected_turn_id is not None:
            result['expectedTurnId'] = self.expected_turn_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentType') is not None:
            self.agent_type = m.get('agentType')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('expectedTurnId') is not None:
            self.expected_turn_id = m.get('expectedTurnId')

        return self

