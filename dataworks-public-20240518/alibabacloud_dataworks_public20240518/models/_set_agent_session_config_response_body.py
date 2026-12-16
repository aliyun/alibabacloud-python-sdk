# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class SetAgentSessionConfigResponseBody(DaraModel):
    def __init__(
        self,
        json_rpc_response: main_models.SetAgentSessionConfigResponseBodyJsonRpcResponse = None,
        request_id: str = None,
    ):
        # The JSON-RPC response.
        self.json_rpc_response = json_rpc_response
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.json_rpc_response:
            self.json_rpc_response.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.json_rpc_response is not None:
            result['JsonRpcResponse'] = self.json_rpc_response.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('JsonRpcResponse') is not None:
            temp_model = main_models.SetAgentSessionConfigResponseBodyJsonRpcResponse()
            self.json_rpc_response = temp_model.from_map(m.get('JsonRpcResponse'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SetAgentSessionConfigResponseBodyJsonRpcResponse(DaraModel):
    def __init__(
        self,
        id: str = None,
        jsonrpc: str = None,
        result: main_models.SetAgentSessionConfigResponseBodyJsonRpcResponseResult = None,
        timestamp: int = None,
    ):
        # The ID of the caller request.
        self.id = id
        # The JSON-RPC version.
        self.jsonrpc = jsonrpc
        # The current session configuration.
        self.result = result
        # The UNIX timestamp. Unit: milliseconds.
        self.timestamp = timestamp

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.jsonrpc is not None:
            result['Jsonrpc'] = self.jsonrpc

        if self.result is not None:
            result['Result'] = self.result.to_map()

        if self.timestamp is not None:
            result['Timestamp'] = self.timestamp

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Jsonrpc') is not None:
            self.jsonrpc = m.get('Jsonrpc')

        if m.get('Result') is not None:
            temp_model = main_models.SetAgentSessionConfigResponseBodyJsonRpcResponseResult()
            self.result = temp_model.from_map(m.get('Result'))

        if m.get('Timestamp') is not None:
            self.timestamp = m.get('Timestamp')

        return self

class SetAgentSessionConfigResponseBodyJsonRpcResponseResult(DaraModel):
    def __init__(
        self,
        config_options: List[main_models.SetAgentSessionConfigResponseBodyJsonRpcResponseResultConfigOptions] = None,
        mode: str = None,
        model_id: str = None,
        reasoning_effort: str = None,
    ):
        # The modes and reasoning effort levels reported by the current runtime and supported by the operation. These options vary with the model. If no complete candidates are available, the corresponding items are omitted. If all items are missing, this field is omitted. Refresh the options based on the latest response each time. To query model candidates, call ListAgentModels.
        self.config_options = config_options
        # The current execution mode. This field is omitted if the value is not provided at runtime.
        self.mode = mode
        # The ID of the effective model. This value corresponds to the ModelId returned by ListAgentModels. When specifying a model in InitialConfigOptions, set the Model field to this value.
        self.model_id = model_id
        # The effective reasoning effort. This field is omitted if the value is not provided at runtime. After a model switch, the actual value returned in this response prevails.
        self.reasoning_effort = reasoning_effort

    def validate(self):
        if self.config_options:
            for v1 in self.config_options:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ConfigOptions'] = []
        if self.config_options is not None:
            for k1 in self.config_options:
                result['ConfigOptions'].append(k1.to_map() if k1 else None)

        if self.mode is not None:
            result['Mode'] = self.mode

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.reasoning_effort is not None:
            result['ReasoningEffort'] = self.reasoning_effort

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.config_options = []
        if m.get('ConfigOptions') is not None:
            for k1 in m.get('ConfigOptions'):
                temp_model = main_models.SetAgentSessionConfigResponseBodyJsonRpcResponseResultConfigOptions()
                self.config_options.append(temp_model.from_map(k1))

        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('ReasoningEffort') is not None:
            self.reasoning_effort = m.get('ReasoningEffort')

        return self

class SetAgentSessionConfigResponseBodyJsonRpcResponseResultConfigOptions(DaraModel):
    def __init__(
        self,
        category: str = None,
        current_value: str = None,
        id: str = None,
        options: List[main_models.SetAgentSessionConfigResponseBodyJsonRpcResponseResultConfigOptionsOptions] = None,
        type: str = None,
    ):
        # The UI category. mode indicates the execution mode, and thought_level indicates the reasoning effort. This field is used only for display grouping.
        self.category = category
        # The current selected value. This value is consistent with the corresponding effective field in the same response.
        self.current_value = current_value
        # The configuration ID. mode corresponds to Mode, and reasoningEffort corresponds to ReasoningEffort. Unrecognized IDs are ignored.
        self.id = id
        # The candidate options for the current session. The options are returned in the runtime order and are still verified by the server during actual configuration.
        self.options = options
        # The configuration type. A value of select indicates single selection from candidate values.
        self.type = type

    def validate(self):
        if self.options:
            for v1 in self.options:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.current_value is not None:
            result['CurrentValue'] = self.current_value

        if self.id is not None:
            result['Id'] = self.id

        result['Options'] = []
        if self.options is not None:
            for k1 in self.options:
                result['Options'].append(k1.to_map() if k1 else None)

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('CurrentValue') is not None:
            self.current_value = m.get('CurrentValue')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        self.options = []
        if m.get('Options') is not None:
            for k1 in m.get('Options'):
                temp_model = main_models.SetAgentSessionConfigResponseBodyJsonRpcResponseResultConfigOptionsOptions()
                self.options.append(temp_model.from_map(k1))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class SetAgentSessionConfigResponseBodyJsonRpcResponseResultConfigOptionsOptions(DaraModel):
    def __init__(
        self,
        name: str = None,
        value: str = None,
    ):
        # The display name. This field is used only for display purposes. If no name is provided at runtime, the candidate value is used.
        self.name = name
        # The candidate value. Pass this value to the corresponding Mode or ReasoningEffort field during configuration.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

