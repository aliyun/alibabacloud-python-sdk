# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class PromptAgentSessionRequest(DaraModel):
    def __init__(
        self,
        id: str = None,
        jsonrpc: str = None,
        params: main_models.PromptAgentSessionRequestParams = None,
    ):
        # The ID passed by the requester. This value is echoed back as is.
        self.id = id
        # The JSON-RPC version. Fixed to 2.0.
        self.jsonrpc = jsonrpc
        # The business parameters.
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
            temp_model = main_models.PromptAgentSessionRequestParams()
            self.params = temp_model.from_map(m.get('Params'))

        return self

class PromptAgentSessionRequestParams(DaraModel):
    def __init__(
        self,
        meta: main_models.PromptAgentSessionRequestParamsMeta = None,
        prompt: List[main_models.PromptAgentSessionRequestParamsPrompt] = None,
        session_id: str = None,
    ):
        # The extended metadata.
        # >Notice: If the name of the agent bound to the specified session is dataworks_ai_assistant_agent (AI Assistant Service), you must provide the instance ID of the AI Assistant Service in the Context.agent.instanceId field of the extended metadata.</notice>
        self.meta = meta
        # The array of user message content blocks. For more information, see https://agentclientprotocol.com/protocol/content.
        self.prompt = prompt
        # The ID of the target session. If the session does not exist, an SSE error frame is returned.
        self.session_id = session_id

    def validate(self):
        if self.meta:
            self.meta.validate()
        if self.prompt:
            for v1 in self.prompt:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.meta is not None:
            result['Meta'] = self.meta.to_map()

        result['Prompt'] = []
        if self.prompt is not None:
            for k1 in self.prompt:
                result['Prompt'].append(k1.to_map() if k1 else None)

        if self.session_id is not None:
            result['SessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Meta') is not None:
            temp_model = main_models.PromptAgentSessionRequestParamsMeta()
            self.meta = temp_model.from_map(m.get('Meta'))

        self.prompt = []
        if m.get('Prompt') is not None:
            for k1 in m.get('Prompt'):
                temp_model = main_models.PromptAgentSessionRequestParamsPrompt()
                self.prompt.append(temp_model.from_map(k1))

        if m.get('SessionId') is not None:
            self.session_id = m.get('SessionId')

        return self

class PromptAgentSessionRequestParamsPrompt(DaraModel):
    def __init__(
        self,
        description: str = None,
        meta: main_models.PromptAgentSessionRequestParamsPromptMeta = None,
        mime_type: str = None,
        name: str = None,
        size: int = None,
        text: str = None,
        title: str = None,
        type: str = None,
        uri: str = None,
    ):
        # The file description.
        self.description = description
        # The prompt metadata extended by DataWorks.
        self.meta = meta
        # The MIME type of the file.
        self.mime_type = mime_type
        # The file name.
        self.name = name
        # The size of the file, in bytes.
        # 
        # Takes effect only when Type is set to `resource_link`.
        self.size = size
        # **The text content.**
        self.text = text
        # The file title.
        self.title = title
        # **The content block type.**
        self.type = type
        # The URI of the file.
        self.uri = uri

    def validate(self):
        if self.meta:
            self.meta.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.meta is not None:
            result['Meta'] = self.meta.to_map()

        if self.mime_type is not None:
            result['MimeType'] = self.mime_type

        if self.name is not None:
            result['Name'] = self.name

        if self.size is not None:
            result['Size'] = self.size

        if self.text is not None:
            result['Text'] = self.text

        if self.title is not None:
            result['Title'] = self.title

        if self.type is not None:
            result['Type'] = self.type

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Meta') is not None:
            temp_model = main_models.PromptAgentSessionRequestParamsPromptMeta()
            self.meta = temp_model.from_map(m.get('Meta'))

        if m.get('MimeType') is not None:
            self.mime_type = m.get('MimeType')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        if m.get('Text') is not None:
            self.text = m.get('Text')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

class PromptAgentSessionRequestParamsPromptMeta(DaraModel):
    def __init__(
        self,
        hide: bool = None,
    ):
        # Specifies whether to hide the prompt from the user. For example, if a user asks a question in the chat dialog box, such as "Sales in the last 7 days", and the calling system retrieves some business domain knowledge through RAG before calling the API operation, this knowledge needs to be added to the agent context but not displayed to the user. In this case, you can set this value to true.
        self.hide = hide

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hide is not None:
            result['Hide'] = self.hide

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Hide') is not None:
            self.hide = m.get('Hide')

        return self

class PromptAgentSessionRequestParamsMeta(DaraModel):
    def __init__(
        self,
        context: Any = None,
        enable_followup_suggestions: bool = None,
        initial_config_options: main_models.PromptAgentSessionRequestParamsMetaInitialConfigOptions = None,
    ):
        # The map type. In custom agent scenarios, some placeholder parameters can be replaced by using this value.
        self.context = context
        # Applies only to Data Agent runtimes that support turn-level configuration. A value of true requests up to three suggestions, false disables suggestions for the current turn, and omitting or passing null inherits the runtime settings. This value applies only to the current turn and is not saved as a session configuration. Subscribe to followup_suggestion through GetAgentSessionEvents, and display the suggestions for the current turn after receiving the successful final state of the Prompt. The absence of suggestions does not affect the completion of the response.
        self.enable_followup_suggestions = enable_followup_suggestions
        # Model, Mode, and ReasoningEffort can be specified independently to overwrite the session and agent default configurations by field. These values participate only in the configuration parse for the current turn and are not saved as default values for the session or agent.
        self.initial_config_options = initial_config_options

    def validate(self):
        if self.initial_config_options:
            self.initial_config_options.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context is not None:
            result['Context'] = self.context

        if self.enable_followup_suggestions is not None:
            result['EnableFollowupSuggestions'] = self.enable_followup_suggestions

        if self.initial_config_options is not None:
            result['InitialConfigOptions'] = self.initial_config_options.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Context') is not None:
            self.context = m.get('Context')

        if m.get('EnableFollowupSuggestions') is not None:
            self.enable_followup_suggestions = m.get('EnableFollowupSuggestions')

        if m.get('InitialConfigOptions') is not None:
            temp_model = main_models.PromptAgentSessionRequestParamsMetaInitialConfigOptions()
            self.initial_config_options = temp_model.from_map(m.get('InitialConfigOptions'))

        return self

class PromptAgentSessionRequestParamsMetaInitialConfigOptions(DaraModel):
    def __init__(
        self,
        mode: str = None,
        model: str = None,
        reasoning_effort: str = None,
    ):
        # Supports plan, default, auto-edit, auto, and yolo. The permission mode is not changed due to model downgrade.
        self.mode = mode
        # Specifies the model identifier to use for the current turn. If the model is offline, the runtime attempts to use the currently available default model.
        self.model = model
        # Supports none, default, low, medium, high, xhigh, and max. If the selected model does not support the specified reasoning effort, the default value of the model is used.
        self.reasoning_effort = reasoning_effort

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mode is not None:
            result['Mode'] = self.mode

        if self.model is not None:
            result['Model'] = self.model

        if self.reasoning_effort is not None:
            result['ReasoningEffort'] = self.reasoning_effort

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Mode') is not None:
            self.mode = m.get('Mode')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('ReasoningEffort') is not None:
            self.reasoning_effort = m.get('ReasoningEffort')

        return self

