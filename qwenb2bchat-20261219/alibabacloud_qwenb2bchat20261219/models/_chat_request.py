# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any, List

from alibabacloud_qwenb2bchat20261219 import models as main_models
from darabonba.model import DaraModel

class ChatRequest(DaraModel):
    def __init__(
        self,
        communication: main_models.ChatRequestCommunication = None,
        data: main_models.ChatRequestData = None,
        params: main_models.ChatRequestParams = None,
    ):
        # Required. Specify requestId, sessionId, and historyOwner. If a fixed application is not bound, you must also specify appId.
        # 
        # This parameter is required.
        self.communication = communication
        # Required object. Only messages are accepted. No default value is provided.
        # 
        # This parameter is required.
        self.data = data
        # Optional. Explicitly specify the Boolean value for responseStreaming. enableThinking controls deep thinking. For standard conversations in the Professional Edition, you can omit medQa and studyQa. The system selects medical Q&A or study tutoring based on the question. Set the corresponding switch to false to disable the capability. Specifying a study agent requires additional authorization.
        self.params = params

    def validate(self):
        if self.communication:
            self.communication.validate()
        if self.data:
            self.data.validate()
        if self.params:
            self.params.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.communication is not None:
            result['communication'] = self.communication.to_map()

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.params is not None:
            result['params'] = self.params.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('communication') is not None:
            temp_model = main_models.ChatRequestCommunication()
            self.communication = temp_model.from_map(m.get('communication'))

        if m.get('data') is not None:
            temp_model = main_models.ChatRequestData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('params') is not None:
            temp_model = main_models.ChatRequestParams()
            self.params = temp_model.from_map(m.get('params'))

        return self

class ChatRequestParams(DaraModel):
    def __init__(
        self,
        debug: Any = None,
        deepthink: str = None,
        direct_agent: str = None,
        enable_text_image_mixed: bool = None,
        max_tokens: int = None,
        output_audio: bool = None,
        response_streaming: bool = None,
        temperature: float = None,
        top_p: float = None,
    ):
        # Optional. Use the exact string debug_level=DEBUG1 to request debugging and diagnostics. When public diagnostics results are generated, you can read them in data.debug. Fields can be omitted.
        self.debug = debug
        # Optional. Use the string true or false. For standard conversations, we recommend that you use the Boolean parameter enableThinking. If both are passed, enableThinking takes precedence.
        self.deepthink = deepthink
        # Omit this field for standard conversations. If authorized, you can set this parameter to study_qa to specify the study agent. If you are not authorized, an HTTP 403 error and PERMISSION_ERROR are returned. To directly call medical services, use MedicalAgentChat of Qwen Health.
        self.direct_agent = direct_agent
        # Optional Boolean value. Controls mixed text and image output when enabled by the selected agent. The gateway retains and passes down this parameter. The default behavior and supported card types follow the agent contract, and no unified default is assumed. Public messages and cards are still parsed based on mimeType and metaData.
        self.enable_text_image_mixed = enable_text_image_mixed
        # Optional. The support status, range, default value, and combination constraints are determined by the selected agent. The gateway does not fabricate a unified default value.
        self.max_tokens = max_tokens
        # Optional. If voice output is activated, set this parameter to true to read the answer aloud. Set this parameter to false or omit it to disable audio output.
        self.output_audio = output_audio
        # Explicitly specify a JSON Boolean value. Set this parameter to false to return a full JSON response, or true to return an SSE stream. If omitted, the service returns an SSE stream if the received Accept header includes text/event-stream or X-DashScope-SSE is set to enable. Otherwise, a full JSON response is returned.
        self.response_streaming = response_streaming
        # Optional. The support status, range, default value, and combination constraints are determined by the selected agent. The gateway does not fabricate a unified default value.
        self.temperature = temperature
        # Optional. The support status, range, default value, and combination constraints are determined by the selected agent. The gateway does not fabricate a unified default value.
        self.top_p = top_p

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.debug is not None:
            result['debug'] = self.debug

        if self.deepthink is not None:
            result['deepthink'] = self.deepthink

        if self.direct_agent is not None:
            result['directAgent'] = self.direct_agent

        if self.enable_text_image_mixed is not None:
            result['enableTextImageMixed'] = self.enable_text_image_mixed

        if self.max_tokens is not None:
            result['maxTokens'] = self.max_tokens

        if self.output_audio is not None:
            result['outputAudio'] = self.output_audio

        if self.response_streaming is not None:
            result['responseStreaming'] = self.response_streaming

        if self.temperature is not None:
            result['temperature'] = self.temperature

        if self.top_p is not None:
            result['topP'] = self.top_p

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('debug') is not None:
            self.debug = m.get('debug')

        if m.get('deepthink') is not None:
            self.deepthink = m.get('deepthink')

        if m.get('directAgent') is not None:
            self.direct_agent = m.get('directAgent')

        if m.get('enableTextImageMixed') is not None:
            self.enable_text_image_mixed = m.get('enableTextImageMixed')

        if m.get('maxTokens') is not None:
            self.max_tokens = m.get('maxTokens')

        if m.get('outputAudio') is not None:
            self.output_audio = m.get('outputAudio')

        if m.get('responseStreaming') is not None:
            self.response_streaming = m.get('responseStreaming')

        if m.get('temperature') is not None:
            self.temperature = m.get('temperature')

        if m.get('topP') is not None:
            self.top_p = m.get('topP')

        return self

class ChatRequestData(DaraModel):
    def __init__(
        self,
        messages: List[main_models.ChatRequestDataMessages] = None,
    ):
        # Required non-empty array. For GATEWAY, pass only the user message for the current turn. For CLIENT, you can pass paired user and assistant historical messages first, followed by the user message for the current turn.
        # 
        # This parameter is required.
        self.messages = messages

    def validate(self):
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.ChatRequestDataMessages()
                self.messages.append(temp_model.from_map(k1))

        return self

class ChatRequestDataMessages(DaraModel):
    def __init__(
        self,
        content: Any = None,
        role: str = None,
    ):
        # Required. For text, you can pass a string directly or use a content block with type=text and fill in the text field. If image input is activated, use a content block with type=image_url and fill in the imageUrl field. Image references can be non-empty strings or objects containing only the url field. The value must be an HTTPS image URL accessible by the service or a complete Base64 data URL. The type=image and the image field with the same name are compatible. For each block, specify only the type and the corresponding content field. The assistant history accepts only text. If file input is activated for the agent in use, provide the file URL according to the integration conventions of the agent. For image examples, see Appendix A.
        # 
        # This parameter is required.
        self.content = content
        # Required. The value can only be user or assistant and is case-sensitive. Both hosting modes must end with the user message for the current turn. Values such as system, tool, unknown roles, or two consecutive user messages are not accepted. The assistant role can only contain text history.
        # 
        # This parameter is required.
        self.role = role

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['content'] = self.content

        if self.role is not None:
            result['role'] = self.role

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('content') is not None:
            self.content = m.get('content')

        if m.get('role') is not None:
            self.role = m.get('role')

        return self

class ChatRequestCommunication(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_scene: str = None,
        history_owner: str = None,
        request_id: str = None,
        session_id: str = None,
        user_info: main_models.ChatRequestCommunicationUserInfo = None,
    ):
        # Conditionally required. You can omit this parameter if the credential is bound to a fixed application. If you specify this parameter, the value must match the bound value. This parameter is required if no application is bound. If the credential restricts available applications, specify an authorized application ID. Otherwise, you can customize the name. The value must be a non-empty string of up to 256 UTF-16 code units. It cannot contain leading or trailing whitespace characters or control characters.
        self.app_id = app_id
        # Optional string. If omitted, no default value is added and the parameter is passed as is. Empty strings are allowed, but null or non-string values are not accepted. Example: customer-service. This parameter is not used as a trusted authentication identity.
        self.app_scene = app_scene
        # Required. GATEWAY indicates that the service manages the history. CLIENT indicates that you provide the history. Ensure session persistence by keeping this value consistent within the same session.
        # 
        # This parameter is required.
        self.history_owner = history_owner
        # Required. Use the same value as the X-Request-Id request header. The value must be 1 to 128 characters in length and can contain only letters, digits, periods, underscores, and hyphens. Colons are not allowed. The value cannot start with gw-ingress-.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Required. Generate the value for the first call and reuse it for subsequent calls in the same session. The value must be 1 to 128 characters in length and can contain only letters, digits, periods, underscores, and hyphens. Colons are not allowed.
        # 
        # This parameter is required.
        self.session_id = session_id
        # Optional object. If omitted, the user identity remains anonymous. This parameter is not automatically required even if user mapping is configured. Explicit user values are validated based on the credential binding and delegation rules. Other fields are optional context.
        self.user_info = user_info

    def validate(self):
        if self.user_info:
            self.user_info.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['appId'] = self.app_id

        if self.app_scene is not None:
            result['appScene'] = self.app_scene

        if self.history_owner is not None:
            result['historyOwner'] = self.history_owner

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        if self.user_info is not None:
            result['userInfo'] = self.user_info.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appId') is not None:
            self.app_id = m.get('appId')

        if m.get('appScene') is not None:
            self.app_scene = m.get('appScene')

        if m.get('historyOwner') is not None:
            self.history_owner = m.get('historyOwner')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        if m.get('userInfo') is not None:
            temp_model = main_models.ChatRequestCommunicationUserInfo()
            self.user_info = temp_model.from_map(m.get('userInfo'))

        return self



class ChatRequestCommunicationUserInfo(DaraModel):
    def __init__(
        self,
        device_id: str = None,
        user_id: str = None,
        user_ip: str = None,
        user_name: str = None,
    ):
        # Optional string. The value can contain up to 256 UTF-16 code units. Null is not accepted. Passing an empty string for plain text requests can pass gateway validation. If the current or historical messages contain media, the value must be a non-blank string without control characters when provided. Omit this parameter if it is not used. Example: device-001.
        self.device_id = device_id
        # You can always omit this parameter. If omitted, the user remains anonymous and user memory is disabled. This parameter is not automatically required even if user mapping is configured. If explicitly provided, the value is validated based on the user binding and delegation rules of the business credential. This is not an Alibaba Cloud UID. The value must be a non-empty string of up to 256 characters and cannot contain leading or trailing whitespace characters or control characters. Example: user-001.
        self.user_id = user_id
        # Optional string. If omitted, no default value is added. This is the business user IP address declared by the customer and is not used to replace the trusted source IP address identified by the gateway. Empty strings are allowed, but null is not accepted. Example: 192.0.2.10.
        self.user_ip = user_ip
        # Optional string. If omitted, no default value is added. Empty strings are allowed, but null is not accepted. Example: Sample user.
        self.user_name = user_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.device_id is not None:
            result['deviceId'] = self.device_id

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.user_ip is not None:
            result['userIp'] = self.user_ip

        if self.user_name is not None:
            result['userName'] = self.user_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('deviceId') is not None:
            self.device_id = m.get('deviceId')

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('userIp') is not None:
            self.user_ip = m.get('userIp')

        if m.get('userName') is not None:
            self.user_name = m.get('userName')

        return self

