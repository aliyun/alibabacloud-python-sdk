# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RespondAgentActionRequest(DaraModel):
    def __init__(
        self,
        action_id: str = None,
        action_kind: str = None,
        agent_type: str = None,
        conversation_id: str = None,
        decision: str = None,
        free_text: str = None,
        option_ids: List[str] = None,
        response_text: str = None,
    ):
        # The ID of the action to respond to. This value is obtained from the action_id field of the action event in the ChatSse event stream.
        # 
        # This parameter is required.
        self.action_id = action_id
        # The action type. Valid values: exec (command execution approval), plugin (plugin operation approval), and question (clarification question). If this parameter is not specified, the type is inferred from the prefix of the actionId.
        self.action_kind = action_kind
        # The agent type. Valid values: MaxAgent (default, MaxCompute intelligent assistant) and DataAgent (data analytics agent).
        self.agent_type = agent_type
        # The conversation ID.
        # 
        # This parameter is required.
        self.conversation_id = conversation_id
        # The approval decision. This parameter is required for approval actions. Valid values: allow-once (allows the action this time) and deny (rejects the action). The value allow-always is not accepted. This field is ignored for question actions. Use optionIds and freeText to answer questions instead.
        # 
        # This parameter is required.
        self.decision = decision
        # The free-text answer for question actions. The maximum length is 2,048 characters. This parameter is accepted only when the question allows free-text answers.
        self.free_text = free_text
        # The list of option IDs for question actions. A maximum of six options are allowed. For single-choice questions, a maximum of one option is allowed. You can specify zero options, but you must provide a non-empty freeText value in this case.
        self.option_ids = option_ids
        # A reserved field. The server does not consume this field.
        self.response_text = response_text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_id is not None:
            result['actionId'] = self.action_id

        if self.action_kind is not None:
            result['actionKind'] = self.action_kind

        if self.agent_type is not None:
            result['agentType'] = self.agent_type

        if self.conversation_id is not None:
            result['conversationId'] = self.conversation_id

        if self.decision is not None:
            result['decision'] = self.decision

        if self.free_text is not None:
            result['freeText'] = self.free_text

        if self.option_ids is not None:
            result['optionIds'] = self.option_ids

        if self.response_text is not None:
            result['responseText'] = self.response_text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('actionId') is not None:
            self.action_id = m.get('actionId')

        if m.get('actionKind') is not None:
            self.action_kind = m.get('actionKind')

        if m.get('agentType') is not None:
            self.agent_type = m.get('agentType')

        if m.get('conversationId') is not None:
            self.conversation_id = m.get('conversationId')

        if m.get('decision') is not None:
            self.decision = m.get('decision')

        if m.get('freeText') is not None:
            self.free_text = m.get('freeText')

        if m.get('optionIds') is not None:
            self.option_ids = m.get('optionIds')

        if m.get('responseText') is not None:
            self.response_text = m.get('responseText')

        return self

