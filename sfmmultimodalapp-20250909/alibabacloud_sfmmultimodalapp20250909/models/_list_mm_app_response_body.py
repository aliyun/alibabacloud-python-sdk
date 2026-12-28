# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_sfmmultimodalapp20250909 import models as main_models
from darabonba.model import DaraModel

class ListMmAppResponseBody(DaraModel):
    def __init__(
        self,
        app_info_list: List[main_models.ListMmAppResponseBodyAppInfoList] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        total_count: int = None,
    ):
        self.app_info_list = app_info_list
        self.page_number = page_number
        self.page_size = page_size
        self.request_id = request_id
        self.total_count = total_count

    def validate(self):
        if self.app_info_list:
            for v1 in self.app_info_list:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['AppInfoList'] = []
        if self.app_info_list is not None:
            for k1 in self.app_info_list:
                result['AppInfoList'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.app_info_list = []
        if m.get('AppInfoList') is not None:
            for k1 in m.get('AppInfoList'):
                temp_model = main_models.ListMmAppResponseBodyAppInfoList()
                self.app_info_list.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListMmAppResponseBodyAppInfoList(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_name: str = None,
        conversation_config: main_models.ListMmAppResponseBodyAppInfoListConversationConfig = None,
        create_user_id: str = None,
        create_user_name: str = None,
        gmt_create: str = None,
        gmt_modified: str = None,
        model_config: main_models.ListMmAppResponseBodyAppInfoListModelConfig = None,
        modify_user_id: str = None,
        modify_user_name: str = None,
        prompt: str = None,
        publish_version: int = None,
        status: int = None,
    ):
        self.app_id = app_id
        self.app_name = app_name
        self.conversation_config = conversation_config
        self.create_user_id = create_user_id
        self.create_user_name = create_user_name
        self.gmt_create = gmt_create
        self.gmt_modified = gmt_modified
        self.model_config = model_config
        self.modify_user_id = modify_user_id
        self.modify_user_name = modify_user_name
        self.prompt = prompt
        self.publish_version = publish_version
        self.status = status

    def validate(self):
        if self.conversation_config:
            self.conversation_config.validate()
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

        if self.conversation_config is not None:
            result['ConversationConfig'] = self.conversation_config.to_map()

        if self.create_user_id is not None:
            result['CreateUserId'] = self.create_user_id

        if self.create_user_name is not None:
            result['CreateUserName'] = self.create_user_name

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.gmt_modified is not None:
            result['GmtModified'] = self.gmt_modified

        if self.model_config is not None:
            result['ModelConfig'] = self.model_config.to_map()

        if self.modify_user_id is not None:
            result['ModifyUserId'] = self.modify_user_id

        if self.modify_user_name is not None:
            result['ModifyUserName'] = self.modify_user_name

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.publish_version is not None:
            result['PublishVersion'] = self.publish_version

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('AppName') is not None:
            self.app_name = m.get('AppName')

        if m.get('ConversationConfig') is not None:
            temp_model = main_models.ListMmAppResponseBodyAppInfoListConversationConfig()
            self.conversation_config = temp_model.from_map(m.get('ConversationConfig'))

        if m.get('CreateUserId') is not None:
            self.create_user_id = m.get('CreateUserId')

        if m.get('CreateUserName') is not None:
            self.create_user_name = m.get('CreateUserName')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('GmtModified') is not None:
            self.gmt_modified = m.get('GmtModified')

        if m.get('ModelConfig') is not None:
            temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfig()
            self.model_config = temp_model.from_map(m.get('ModelConfig'))

        if m.get('ModifyUserId') is not None:
            self.modify_user_id = m.get('ModifyUserId')

        if m.get('ModifyUserName') is not None:
            self.modify_user_name = m.get('ModifyUserName')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('PublishVersion') is not None:
            self.publish_version = m.get('PublishVersion')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

class ListMmAppResponseBodyAppInfoListModelConfig(DaraModel):
    def __init__(
        self,
        audio_model: str = None,
        enable_intent_recognize: bool = None,
        enable_transition: bool = None,
        function_calling: List[main_models.ListMmAppResponseBodyAppInfoListModelConfigFunctionCalling] = None,
        history_limit: str = None,
        intent_only_switch: bool = None,
        language: str = None,
        mcp_servers: List[main_models.ListMmAppResponseBodyAppInfoListModelConfigMcpServers] = None,
        model_type: str = None,
        open_function_calling: bool = None,
        open_mcp: bool = None,
        open_memory: bool = None,
        open_web_search: bool = None,
        search_model: str = None,
        search_strategy: str = None,
        text_modal: str = None,
        user_prompt_params: List[main_models.ListMmAppResponseBodyAppInfoListModelConfigUserPromptParams] = None,
        user_query_params: List[main_models.ListMmAppResponseBodyAppInfoListModelConfigUserQueryParams] = None,
    ):
        self.audio_model = audio_model
        self.enable_intent_recognize = enable_intent_recognize
        self.enable_transition = enable_transition
        self.function_calling = function_calling
        self.history_limit = history_limit
        self.intent_only_switch = intent_only_switch
        self.language = language
        self.mcp_servers = mcp_servers
        self.model_type = model_type
        self.open_function_calling = open_function_calling
        self.open_mcp = open_mcp
        self.open_memory = open_memory
        self.open_web_search = open_web_search
        self.search_model = search_model
        self.search_strategy = search_strategy
        self.text_modal = text_modal
        self.user_prompt_params = user_prompt_params
        self.user_query_params = user_query_params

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
        if self.user_query_params:
            for v1 in self.user_query_params:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audio_model is not None:
            result['AudioModel'] = self.audio_model

        if self.enable_intent_recognize is not None:
            result['EnableIntentRecognize'] = self.enable_intent_recognize

        if self.enable_transition is not None:
            result['EnableTransition'] = self.enable_transition

        result['FunctionCalling'] = []
        if self.function_calling is not None:
            for k1 in self.function_calling:
                result['FunctionCalling'].append(k1.to_map() if k1 else None)

        if self.history_limit is not None:
            result['HistoryLimit'] = self.history_limit

        if self.intent_only_switch is not None:
            result['IntentOnlySwitch'] = self.intent_only_switch

        if self.language is not None:
            result['Language'] = self.language

        result['McpServers'] = []
        if self.mcp_servers is not None:
            for k1 in self.mcp_servers:
                result['McpServers'].append(k1.to_map() if k1 else None)

        if self.model_type is not None:
            result['ModelType'] = self.model_type

        if self.open_function_calling is not None:
            result['OpenFunctionCalling'] = self.open_function_calling

        if self.open_mcp is not None:
            result['OpenMcp'] = self.open_mcp

        if self.open_memory is not None:
            result['OpenMemory'] = self.open_memory

        if self.open_web_search is not None:
            result['OpenWebSearch'] = self.open_web_search

        if self.search_model is not None:
            result['SearchModel'] = self.search_model

        if self.search_strategy is not None:
            result['SearchStrategy'] = self.search_strategy

        if self.text_modal is not None:
            result['TextModal'] = self.text_modal

        result['UserPromptParams'] = []
        if self.user_prompt_params is not None:
            for k1 in self.user_prompt_params:
                result['UserPromptParams'].append(k1.to_map() if k1 else None)

        result['UserQueryParams'] = []
        if self.user_query_params is not None:
            for k1 in self.user_query_params:
                result['UserQueryParams'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AudioModel') is not None:
            self.audio_model = m.get('AudioModel')

        if m.get('EnableIntentRecognize') is not None:
            self.enable_intent_recognize = m.get('EnableIntentRecognize')

        if m.get('EnableTransition') is not None:
            self.enable_transition = m.get('EnableTransition')

        self.function_calling = []
        if m.get('FunctionCalling') is not None:
            for k1 in m.get('FunctionCalling'):
                temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfigFunctionCalling()
                self.function_calling.append(temp_model.from_map(k1))

        if m.get('HistoryLimit') is not None:
            self.history_limit = m.get('HistoryLimit')

        if m.get('IntentOnlySwitch') is not None:
            self.intent_only_switch = m.get('IntentOnlySwitch')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        self.mcp_servers = []
        if m.get('McpServers') is not None:
            for k1 in m.get('McpServers'):
                temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfigMcpServers()
                self.mcp_servers.append(temp_model.from_map(k1))

        if m.get('ModelType') is not None:
            self.model_type = m.get('ModelType')

        if m.get('OpenFunctionCalling') is not None:
            self.open_function_calling = m.get('OpenFunctionCalling')

        if m.get('OpenMcp') is not None:
            self.open_mcp = m.get('OpenMcp')

        if m.get('OpenMemory') is not None:
            self.open_memory = m.get('OpenMemory')

        if m.get('OpenWebSearch') is not None:
            self.open_web_search = m.get('OpenWebSearch')

        if m.get('SearchModel') is not None:
            self.search_model = m.get('SearchModel')

        if m.get('SearchStrategy') is not None:
            self.search_strategy = m.get('SearchStrategy')

        if m.get('TextModal') is not None:
            self.text_modal = m.get('TextModal')

        self.user_prompt_params = []
        if m.get('UserPromptParams') is not None:
            for k1 in m.get('UserPromptParams'):
                temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfigUserPromptParams()
                self.user_prompt_params.append(temp_model.from_map(k1))

        self.user_query_params = []
        if m.get('UserQueryParams') is not None:
            for k1 in m.get('UserQueryParams'):
                temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfigUserQueryParams()
                self.user_query_params.append(temp_model.from_map(k1))

        return self

class ListMmAppResponseBodyAppInfoListModelConfigUserQueryParams(DaraModel):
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

class ListMmAppResponseBodyAppInfoListModelConfigUserPromptParams(DaraModel):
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

class ListMmAppResponseBodyAppInfoListModelConfigMcpServers(DaraModel):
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

class ListMmAppResponseBodyAppInfoListModelConfigFunctionCalling(DaraModel):
    def __init__(
        self,
        function: main_models.ListMmAppResponseBodyAppInfoListModelConfigFunctionCallingFunction = None,
        type: str = None,
    ):
        self.function = function
        self.type = type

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

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Function') is not None:
            temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfigFunctionCallingFunction()
            self.function = temp_model.from_map(m.get('Function'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListMmAppResponseBodyAppInfoListModelConfigFunctionCallingFunction(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        parameters: main_models.ListMmAppResponseBodyAppInfoListModelConfigFunctionCallingFunctionParameters = None,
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
            temp_model = main_models.ListMmAppResponseBodyAppInfoListModelConfigFunctionCallingFunctionParameters()
            self.parameters = temp_model.from_map(m.get('Parameters'))

        return self

class ListMmAppResponseBodyAppInfoListModelConfigFunctionCallingFunctionParameters(DaraModel):
    def __init__(
        self,
        properties: Dict[str, main_models.AppInfoListModelConfigFunctionCallingFunctionParametersPropertiesValue] = None,
        required: str = None,
        type: str = None,
    ):
        self.properties = properties
        self.required = required
        self.type = type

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

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.properties = {}
        if m.get('Properties') is not None:
            for k1, v1 in m.get('Properties').items():
                temp_model = main_models.AppInfoListModelConfigFunctionCallingFunctionParametersPropertiesValue()
                self.properties[k1] = temp_model.from_map(v1)

        if m.get('Required') is not None:
            self.required = m.get('Required')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class ListMmAppResponseBodyAppInfoListConversationConfig(DaraModel):
    def __init__(
        self,
        asr_model: str = None,
        open_asr: bool = None,
        open_tts: bool = None,
        tts_model: str = None,
    ):
        self.asr_model = asr_model
        self.open_asr = open_asr
        self.open_tts = open_tts
        self.tts_model = tts_model

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.asr_model is not None:
            result['AsrModel'] = self.asr_model

        if self.open_asr is not None:
            result['OpenAsr'] = self.open_asr

        if self.open_tts is not None:
            result['OpenTts'] = self.open_tts

        if self.tts_model is not None:
            result['TtsModel'] = self.tts_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AsrModel') is not None:
            self.asr_model = m.get('AsrModel')

        if m.get('OpenAsr') is not None:
            self.open_asr = m.get('OpenAsr')

        if m.get('OpenTts') is not None:
            self.open_tts = m.get('OpenTts')

        if m.get('TtsModel') is not None:
            self.tts_model = m.get('TtsModel')

        return self

