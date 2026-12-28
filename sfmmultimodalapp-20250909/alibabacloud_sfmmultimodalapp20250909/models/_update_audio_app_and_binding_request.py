# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_sfmmultimodalapp20250909 import models as main_models
from darabonba.model import DaraModel

class UpdateAudioAppAndBindingRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_name: str = None,
        model_config: main_models.UpdateAudioAppAndBindingRequestModelConfig = None,
        prompt: str = None,
        workspace_id: str = None,
    ):
        self.app_id = app_id
        self.app_name = app_name
        self.model_config = model_config
        self.prompt = prompt
        self.workspace_id = workspace_id

    def validate(self):
        if self.model_config:
            self.model_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.app_name is not None:
            result['AppName'] = self.app_name

        if self.model_config is not None:
            result['ModelConfig'] = self.model_config.to_map()

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.workspace_id is not None:
            result['WorkspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('ModelConfig') is not None:
            temp_model = main_models.UpdateAudioAppAndBindingRequestModelConfig()
            self.model_config = temp_model.from_map(m.get('ModelConfig'))

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('WorkspaceId') is not None:
            self.workspace_id = m.get('WorkspaceId')

        return self

class UpdateAudioAppAndBindingRequestModelConfig(DaraModel):
    def __init__(
        self,
        audio_model: str = None,
        function_calling: List[main_models.UpdateAudioAppAndBindingRequestModelConfigFunctionCalling] = None,
        history_limit: int = None,
        language: str = None,
        mcp_servers: List[main_models.UpdateAudioAppAndBindingRequestModelConfigMcpServers] = None,
        open_function_calling: bool = None,
        open_mcp: bool = None,
        open_web_search: bool = None,
        user_prompt_params: List[main_models.UpdateAudioAppAndBindingRequestModelConfigUserPromptParams] = None,
    ):
        self.audio_model = audio_model
        self.function_calling = function_calling
        self.history_limit = history_limit
        self.language = language
        self.mcp_servers = mcp_servers
        self.open_function_calling = open_function_calling
        self.open_mcp = open_mcp
        self.open_web_search = open_web_search
        self.user_prompt_params = user_prompt_params

    def validate(self):
        if self.function_calling:
            for v1 in self.function_calling:
                 if v1:
                    v1.validate()
        if self.mcp_servers:
            for v1 in self.mcp_servers:
                 if v1:
                    v1.validate()
        if self.user_prompt_params:
            for v1 in self.user_prompt_params:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_model is not None:
            result['AudioModel'] = self.audio_model

        result['FunctionCalling'] = []
        if self.function_calling is not None:
            for k1 in self.function_calling:
                result['FunctionCalling'].append(k1.to_map() if k1 else None)

        if self.history_limit is not None:
            result['HistoryLimit'] = self.history_limit

        if self.language is not None:
            result['Language'] = self.language

        result['McpServers'] = []
        if self.mcp_servers is not None:
            for k1 in self.mcp_servers:
                result['McpServers'].append(k1.to_map() if k1 else None)

        if self.open_function_calling is not None:
            result['OpenFunctionCalling'] = self.open_function_calling

        if self.open_mcp is not None:
            result['OpenMcp'] = self.open_mcp

        if self.open_web_search is not None:
            result['OpenWebSearch'] = self.open_web_search

        result['UserPromptParams'] = []
        if self.user_prompt_params is not None:
            for k1 in self.user_prompt_params:
                result['UserPromptParams'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioModel') is not None:
            self.audio_model = m.get('AudioModel')

        self.function_calling = []
        if m.get('FunctionCalling') is not None:
            for k1 in m.get('FunctionCalling'):
                temp_model = main_models.UpdateAudioAppAndBindingRequestModelConfigFunctionCalling()
                self.function_calling.append(temp_model.from_map(k1))

        if m.get('HistoryLimit') is not None:
            self.history_limit = m.get('HistoryLimit')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        self.mcp_servers = []
        if m.get('McpServers') is not None:
            for k1 in m.get('McpServers'):
                temp_model = main_models.UpdateAudioAppAndBindingRequestModelConfigMcpServers()
                self.mcp_servers.append(temp_model.from_map(k1))

        if m.get('OpenFunctionCalling') is not None:
            self.open_function_calling = m.get('OpenFunctionCalling')

        if m.get('OpenMcp') is not None:
            self.open_mcp = m.get('OpenMcp')

        if m.get('OpenWebSearch') is not None:
            self.open_web_search = m.get('OpenWebSearch')

        self.user_prompt_params = []
        if m.get('UserPromptParams') is not None:
            for k1 in m.get('UserPromptParams'):
                temp_model = main_models.UpdateAudioAppAndBindingRequestModelConfigUserPromptParams()
                self.user_prompt_params.append(temp_model.from_map(k1))

        return self

class UpdateAudioAppAndBindingRequestModelConfigUserPromptParams(DaraModel):
    def __init__(
        self,
        default_value: str = None,
        description: str = None,
        name: str = None,
        type: str = None,
    ):
        self.default_value = default_value
        self.description = description
        self.name = name
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_value is not None:
            result['DefaultValue'] = self.default_value

        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultValue') is not None:
            self.default_value = m.get('DefaultValue')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class UpdateAudioAppAndBindingRequestModelConfigMcpServers(DaraModel):
    def __init__(
        self,
        allowed_tools: List[str] = None,
        authorization: str = None,
        headers: Dict[str, str] = None,
        server_label: str = None,
        server_url: str = None,
    ):
        self.allowed_tools = allowed_tools
        self.authorization = authorization
        self.headers = headers
        self.server_label = server_label
        self.server_url = server_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allowed_tools is not None:
            result['AllowedTools'] = self.allowed_tools

        if self.authorization is not None:
            result['Authorization'] = self.authorization

        if self.headers is not None:
            result['Headers'] = self.headers

        if self.server_label is not None:
            result['ServerLabel'] = self.server_label

        if self.server_url is not None:
            result['ServerUrl'] = self.server_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowedTools') is not None:
            self.allowed_tools = m.get('AllowedTools')

        if m.get('Authorization') is not None:
            self.authorization = m.get('Authorization')

        if m.get('Headers') is not None:
            self.headers = m.get('Headers')

        if m.get('ServerLabel') is not None:
            self.server_label = m.get('ServerLabel')

        if m.get('ServerUrl') is not None:
            self.server_url = m.get('ServerUrl')

        return self

class UpdateAudioAppAndBindingRequestModelConfigFunctionCalling(DaraModel):
    def __init__(
        self,
        function: main_models.UpdateAudioAppAndBindingRequestModelConfigFunctionCallingFunction = None,
    ):
        self.function = function

    def validate(self):
        if self.function:
            self.function.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.function is not None:
            result['Function'] = self.function.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Function') is not None:
            temp_model = main_models.UpdateAudioAppAndBindingRequestModelConfigFunctionCallingFunction()
            self.function = temp_model.from_map(m.get('Function'))

        return self

class UpdateAudioAppAndBindingRequestModelConfigFunctionCallingFunction(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        parameters: main_models.UpdateAudioAppAndBindingRequestModelConfigFunctionCallingFunctionParameters = None,
    ):
        self.description = description
        self.name = name
        self.parameters = parameters

    def validate(self):
        if self.parameters:
            self.parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        if self.parameters is not None:
            result['Parameters'] = self.parameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Parameters') is not None:
            temp_model = main_models.UpdateAudioAppAndBindingRequestModelConfigFunctionCallingFunctionParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        return self

class UpdateAudioAppAndBindingRequestModelConfigFunctionCallingFunctionParameters(DaraModel):
    def __init__(
        self,
        properties: Dict[str, main_models.ModelConfigFunctionCallingFunctionParametersPropertiesValue] = None,
        required: List[str] = None,
    ):
        self.properties = properties
        self.required = required

    def validate(self):
        if self.properties:
            for v1 in self.properties.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Properties'] = {}
        if self.properties is not None:
            for k1, v1 in self.properties.items():
                result['Properties'][k1] = v1.to_map() if v1 else None

        if self.required is not None:
            result['Required'] = self.required

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.properties = {}
        if m.get('Properties') is not None:
            for k1, v1 in m.get('Properties').items():
                temp_model = main_models.ModelConfigFunctionCallingFunctionParametersPropertiesValue()
                self.properties[k1] = temp_model.from_map(v1)

        if m.get('Required') is not None:
            self.required = m.get('Required')

        return self

