# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ossagent20260622 import models as main_models
from darabonba.model import DaraModel

class ConfirmRequest(DaraModel):
    def __init__(
        self,
        confirmed: bool = None,
        phase: str = None,
        reason: str = None,
        session_id: str = None,
        tool_calls: List[main_models.ConfirmRequestToolCalls] = None,
        env: str = None,
    ):
        # Specifies whether the tool execution is approved.
        self.confirmed = confirmed
        # The current execution phase.
        self.phase = phase
        # The reason for the tool call decision.
        self.reason = reason
        # The ID of the Q&A session.
        self.session_id = session_id
        # The tool invocations.
        self.tool_calls = tool_calls
        # The dedicated environment name of the agent.
        self.env = env

    def validate(self):
        if self.tool_calls:
            for v1 in self.tool_calls:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.confirmed is not None:
            result['confirmed'] = self.confirmed

        if self.phase is not None:
            result['phase'] = self.phase

        if self.reason is not None:
            result['reason'] = self.reason

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        result['toolCalls'] = []
        if self.tool_calls is not None:
            for k1 in self.tool_calls:
                result['toolCalls'].append(k1.to_map() if k1 else None)

        if self.env is not None:
            result['env'] = self.env

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('confirmed') is not None:
            self.confirmed = m.get('confirmed')

        if m.get('phase') is not None:
            self.phase = m.get('phase')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        self.tool_calls = []
        if m.get('toolCalls') is not None:
            for k1 in m.get('toolCalls'):
                temp_model = main_models.ConfirmRequestToolCalls()
                self.tool_calls.append(temp_model.from_map(k1))

        if m.get('env') is not None:
            self.env = m.get('env')

        return self

class ConfirmRequestToolCalls(DaraModel):
    def __init__(
        self,
        id: str = None,
        input: Dict[str, Any] = None,
        input_type: str = None,
        modified_input: Dict[str, Any] = None,
        name: str = None,
        requires_confirmation: bool = None,
        requires_param_input: bool = None,
    ):
        # The tool ID returned by the Chat operation.
        self.id = id
        # The parameters for the tool invocation, returned by the Chat operation.
        self.input = input
        # The type of the tool invocation, returned by the Chat operation.
        self.input_type = input_type
        # The command executed during the tool invocation, returned by the Chat operation.
        self.modified_input = modified_input
        # The consumer name.
        self.name = name
        # Specifies whether the user needs to provide the confirmed field. This value is returned by the Chat operation.
        self.requires_confirmation = requires_confirmation
        # Specifies whether the user needs to provide modified parameters. This value is returned by the Chat operation.
        self.requires_param_input = requires_param_input

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.input is not None:
            result['input'] = self.input

        if self.input_type is not None:
            result['inputType'] = self.input_type

        if self.modified_input is not None:
            result['modifiedInput'] = self.modified_input

        if self.name is not None:
            result['name'] = self.name

        if self.requires_confirmation is not None:
            result['requiresConfirmation'] = self.requires_confirmation

        if self.requires_param_input is not None:
            result['requiresParamInput'] = self.requires_param_input

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('input') is not None:
            self.input = m.get('input')

        if m.get('inputType') is not None:
            self.input_type = m.get('inputType')

        if m.get('modifiedInput') is not None:
            self.modified_input = m.get('modifiedInput')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('requiresConfirmation') is not None:
            self.requires_confirmation = m.get('requiresConfirmation')

        if m.get('requiresParamInput') is not None:
            self.requires_param_input = m.get('requiresParamInput')

        return self

