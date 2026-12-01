# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any, List

from alibabacloud_qwenb2bchat20261121 import models as main_models
from darabonba.model import DaraModel

class ChatRequest(DaraModel):
    def __init__(
        self,
        communication: main_models.ChatRequestCommunication = None,
        data: main_models.ChatRequestData = None,
        params: main_models.ChatRequestParams = None,
    ):
        # The required object that carries the business request ID, customer session, and history ownership. The business application or user identity is provided according to credential binding or delegation rules. It is not a container for POP system UIDs.
        # 
        # This parameter is required.
        self.communication = communication
        # The required object that only accepts messages. No default value.
        # 
        # This parameter is required.
        self.data = data
        # The optional business parameter object, which cannot be null. responseStreaming selects the response format, and historyOwner is filled in communication. Agent extensions forward JSON values and are used only when explicitly agreed upon by the selected agent. The extension types, allowed values, default values, and combination constraints are subject to the integration conventions of the selected agent.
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
        # The optional field. Use the exact string debug_level=DEBUG1 to request joint debugging diagnostics. When public diagnostic results are generated, they can be read in data.debug. Fields are allowed to be missing.
        self.debug = debug
        # The optional string. The exact string true requests deep thinking. The string false or omission uses normal routing. The JSON Boolean value true does not enable deep thinking in the hub. Deep thinking also requires the corresponding capability to be enabled.
        self.deepthink = deepthink
        # The optional string that selects the agent to use for the current turn. It must be an exact match for the authorization scope. It cannot be null, blank, or contain leading or trailing whitespace characters. If there is no authorization, a 403 DIRECT_AGENT_FORBIDDEN error is returned. Use med_qa for medical Q&A with authorization and study_qa for learning Q&A. If omitted, the default service processing method is used.
        self.direct_agent = direct_agent
        # The optional Boolean value that controls text-and-image mixed output when enabled by the selected agent. The gateway retains and passes it down. The default behavior and supported card types are subject to the agent contract. Do not assume a unified default. Public messages and cards are still parsed according to mimeType and metaData.
        self.enable_text_image_mixed = enable_text_image_mixed
        # The optional field. The support status, range, default value, and combination constraints are determined by the selected agent. The gateway does not fabricate a unified default.
        self.max_tokens = max_tokens
        # The optional JSON Boolean value. true requests the gateway to read the business response aloud. The HTTP audio resource must be enabled, and the response must contain readable text. false or omission does not request additional speech. The JSON response may contain audioFrames, and SSE may have separate audio events.
        self.output_audio = output_audio
        # The optional JSON Boolean value. false returns a complete JSON response at once, and true returns SSE. If omitted, SSE is used if the actual back-to-origin Accept header includes text/event-stream or X-DashScope-SSE is enable. Otherwise, JSON is used. Strings, numbers, and null are all invalid. Explicitly passing a value is recommended.
        self.response_streaming = response_streaming
        # The optional field. The support status, range, default value, and combination constraints are determined by the selected agent. The gateway does not fabricate a unified default.
        self.temperature = temperature
        # The optional field. The support status, range, default value, and combination constraints are determined by the selected agent. The gateway does not fabricate a unified default.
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
        # The required non-empty array. For GATEWAY, there is exactly one `user` message for the current turn per round. For CLIENT, there are zero to multiple complete pairs of `user` and `assistant` history, followed by the `user` message for the current turn. The number of history entries is limited by the tenant policy. Each message can only have role and content.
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
        # The required field. For text, you can directly pass a string or use a content block with type=text and fill in the text field. When image input is enabled, use a content block with type=image_url and fill in the imageUrl field. Image references can be non-empty strings or objects containing only url. The value must be an HTTPS image URL accessible to the service or a complete Base64 data URL. The compatible type=image and the identically named image field are supported. For each block, fill in only the type and the corresponding content field. The `assistant` history only accepts text. If you have confirmed that the agent in use has the file input capability enabled, provide the file URL according to the integration conventions of the agent. For image examples, see Appendix A.
        # 
        # This parameter is required.
        self.content = content
        # The required field, which can only be user or assistant. It is case-sensitive. Both hosting modes end with the `user` message for the current turn. system, tool, unknown roles, or two consecutive `user` messages are not accepted. The `assistant` history can only contain text.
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
        # The conditionally required field, which depends on the application authorization of the business credentials. It can be omitted for fixed applications. If provided, it must match the bound value. In delegation scenarios, provide it according to the authorization. The identity value must be non-empty, up to 256 characters long, and contain no leading or trailing whitespace or control characters. Example: example-app.
        self.app_id = app_id
        # The optional string. If omitted, no value is added, and it is passed as is. Empty strings are allowed, but null or non-string values are not accepted. Example: customer-service. It is not used as a trusted authentication identity.
        self.app_scene = app_scene
        # The required field for each turn, which must be GATEWAY or CLIENT. It is case-sensitive and has no default value. For GATEWAY, pass only the `user` message for the current turn. For CLIENT, pass the paired `user` and `assistant` history and the `user` message for the current turn. It cannot be switched after the first determination; otherwise, a 409 error is returned. It can only be placed in communication.historyOwner, not at the top level or in params.
        # 
        # This parameter is required.
        self.history_owner = history_owner
        # The required field, which must be exactly the same as X-Request-Id. It must match the pattern [A-Za-z0-9._:-]{1,128} and must not use the gw-ingress- prefix. Example: chat-20261118-001. It is used for correlation and is not an execution deduplication token.
        # 
        # This parameter is required.
        self.request_id = request_id
        # The required field. The session ID created by the customer, which must match the pattern [A-Za-z0-9._:-]{1,512}. Example: conversation-001. Reuse it to continue the conversation in the same session, and keep the same identity and historyOwner. No default value. It is different from the business user ID, order number, or service instance ID.
        # 
        # This parameter is required.
        self.session_id = session_id
        # The optional object. If omitted, the user identity remains anonymous. It does not become required simply because user mapping is configured. Explicit user values are verified according to credential binding or delegation rules. Other fields are optional context.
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
        # The optional string, up to 256 UTF-16 code units. Null is not accepted. Passing an empty string for plain text requests can pass gateway verification. If the current turn or history messages contain media, it must be a non-blank string without control characters when provided. Omit it when not in use. Example: device-001.
        self.device_id = device_id
        # This field can always be omitted. If omitted, the user remains anonymous and user memory is not enabled. It does not automatically become required when user mapping is configured. If explicitly provided, it is verified according to the user binding or delegation rules of the business credentials. It is not an Alibaba Cloud UID. It must be non-empty, up to 256 characters long, and contain no leading or trailing whitespace or control characters. Example: user-001.
        self.user_id = user_id
        # The optional string. If omitted, no value is added. It is the business user IP declared by the customer and is not used to replace the trusted source IP identified by the gateway. Empty strings are allowed, but null is not accepted. Example: 192.0.2.10.
        self.user_ip = user_ip
        # The optional string. If omitted, no value is added. Empty strings are allowed, but null is not accepted. Example: Sample User.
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

