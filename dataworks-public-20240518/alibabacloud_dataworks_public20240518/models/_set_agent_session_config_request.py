# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class SetAgentSessionConfigRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        jsonrpc: str = None,
        params: main_models.SetAgentSessionConfigRequestParams = None,
    ):
        # The ID of the caller request.
        self.id = id
        # The JSON-RPC version.
        self.jsonrpc = jsonrpc
        # The session configuration update request.
        # 
        # This parameter is required.
        self.params = params

    def validate(self):
        if self.params:
            self.params.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.jsonrpc is not None:
            result['Jsonrpc'] = self.jsonrpc

        if self.params is not None:
            result['Params'] = self.params.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Jsonrpc') is not None:
            self.jsonrpc = m.get('Jsonrpc')

        if m.get('Params') is not None:
            temp_model = main_models.SetAgentSessionConfigRequestParams()
            self.params = temp_model.from_map(m.get('Params'))

        return self

class SetAgentSessionConfigRequestParams(DaraModel):
    def __init__(
        self,
        mode: str = None,
        model_id: str = None,
        reasoning_effort: str = None,
        session_id: str = None,
    ):
        # Optional. The target execution mode. Valid values: plan, default, auto-edit, auto, and yolo. The actual valid values depend on the modes allowed for the current session.
        self.mode = mode
        # The ID of the target model. Specify a model ID supported by the current session.
        self.model_id = model_id
        # Optional. The target reasoning effort. You can call ListAgentModels to query the reasoning effort levels supported by the target model. If you set this parameter to default, the default value of the model is used.
        self.reasoning_effort = reasoning_effort
        # The session ID returned by CreateAgentSession.
        # 
        # This parameter is required.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['Mode'] = self.mode

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.reasoning_effort is not None:
            result['ReasoningEffort'] = self.reasoning_effort

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ReasoningEffort') is not None:
            self.reasoning_effort = m.get('ReasoningEffort')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

