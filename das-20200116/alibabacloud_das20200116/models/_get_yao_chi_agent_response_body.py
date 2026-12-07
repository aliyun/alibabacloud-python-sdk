# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_das20200116 import models as main_models
from darabonba.model import DaraModel

class GetYaoChiAgentResponseBody(DaraModel):
    def __init__(
        self,
        content: str = None,
        function_call: List[main_models.GetYaoChiAgentResponseBodyFunctionCall] = None,
        parent_id: str = None,
        product: str = None,
        query_id: str = None,
        reasoning_content: str = None,
        request_id: str = None,
        session_id: str = None,
        sub_agent_call: List[main_models.GetYaoChiAgentResponseBodySubAgentCall] = None,
        ui_function_call: List[main_models.GetYaoChiAgentResponseBodyUiFunctionCall] = None,
    ):
        # The response content.
        self.content = content
        # The list of tool calling invokes.
        self.function_call = function_call
        # The parent ID. This field exists only when the message is output by a sub-agent, and its value is the sub-agent ID.
        self.parent_id = parent_id
        # The type of the cloud service.
        self.product = product
        # The query ID, which is the same as the QueryId request parameter.
        self.query_id = query_id
        # The reasoning content of the model.
        self.reasoning_content = reasoning_content
        # The request ID.
        self.request_id = request_id
        # The session ID, which is the same as the SessionId request parameter.
        self.session_id = session_id
        # The list of sub-agent call information.
        self.sub_agent_call = sub_agent_call
        # The list of card tool calling invokes.
        self.ui_function_call = ui_function_call

    def validate(self):
        if self.function_call:
            for v1 in self.function_call:
                 if v1:
                    v1.validate()
        if self.sub_agent_call:
            for v1 in self.sub_agent_call:
                 if v1:
                    v1.validate()
        if self.ui_function_call:
            for v1 in self.ui_function_call:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        result['FunctionCall'] = []
        if self.function_call is not None:
            for k1 in self.function_call:
                result['FunctionCall'].append(k1.to_map() if k1 else None)

        if self.parent_id is not None:
            result['ParentId'] = self.parent_id

        if self.product is not None:
            result['Product'] = self.product

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.reasoning_content is not None:
            result['ReasoningContent'] = self.reasoning_content

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        result['SubAgentCall'] = []
        if self.sub_agent_call is not None:
            for k1 in self.sub_agent_call:
                result['SubAgentCall'].append(k1.to_map() if k1 else None)

        result['UiFunctionCall'] = []
        if self.ui_function_call is not None:
            for k1 in self.ui_function_call:
                result['UiFunctionCall'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        self.function_call = []
        if m.get('FunctionCall') is not None:
            for k1 in m.get('FunctionCall'):
                temp_model = main_models.GetYaoChiAgentResponseBodyFunctionCall()
                self.function_call.append(temp_model.from_map(k1))

        if m.get('ParentId') is not None:
            self.parent_id = m.get('ParentId')

        if m.get('Product') is not None:
            self.product = m.get('Product')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('ReasoningContent') is not None:
            self.reasoning_content = m.get('ReasoningContent')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        self.sub_agent_call = []
        if m.get('SubAgentCall') is not None:
            for k1 in m.get('SubAgentCall'):
                temp_model = main_models.GetYaoChiAgentResponseBodySubAgentCall()
                self.sub_agent_call.append(temp_model.from_map(k1))

        self.ui_function_call = []
        if m.get('UiFunctionCall') is not None:
            for k1 in m.get('UiFunctionCall'):
                temp_model = main_models.GetYaoChiAgentResponseBodyUiFunctionCall()
                self.ui_function_call.append(temp_model.from_map(k1))

        return self

class GetYaoChiAgentResponseBodyUiFunctionCall(DaraModel):
    def __init__(
        self,
        args_text: str = None,
        tool_name: str = None,
    ):
        # The arguments for the card tool.
        self.args_text = args_text
        # The name of the card tool.
        self.tool_name = tool_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.args_text is not None:
            result['ArgsText'] = self.args_text

        if self.tool_name is not None:
            result['ToolName'] = self.tool_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ArgsText') is not None:
            self.args_text = m.get('ArgsText')

        if m.get('ToolName') is not None:
            self.tool_name = m.get('ToolName')

        return self

class GetYaoChiAgentResponseBodySubAgentCall(DaraModel):
    def __init__(
        self,
        status: str = None,
        sub_agent_id: str = None,
        sub_agent_name: str = None,
    ):
        # The status of the sub-agent.
        self.status = status
        # The sub-agent ID.
        self.sub_agent_id = sub_agent_id
        # The name of the sub-agent.
        self.sub_agent_name = sub_agent_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['Status'] = self.status

        if self.sub_agent_id is not None:
            result['SubAgentId'] = self.sub_agent_id

        if self.sub_agent_name is not None:
            result['SubAgentName'] = self.sub_agent_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('SubAgentId') is not None:
            self.sub_agent_id = m.get('SubAgentId')

        if m.get('SubAgentName') is not None:
            self.sub_agent_name = m.get('SubAgentName')

        return self

class GetYaoChiAgentResponseBodyFunctionCall(DaraModel):
    def __init__(
        self,
        arguments: str = None,
        id: str = None,
        name: str = None,
        status: str = None,
    ):
        # The arguments for the called tool.
        self.arguments = arguments
        # The tool ID.
        self.id = id
        # The name of the called tool.
        self.name = name
        # The status of the tool calling invoke.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.arguments is not None:
            result['Arguments'] = self.arguments

        if self.id is not None:
            result['Id'] = self.id

        if self.name is not None:
            result['Name'] = self.name

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Arguments') is not None:
            self.arguments = m.get('Arguments')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

