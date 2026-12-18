# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any, List

from alibabacloud_qwenb2bchat20261215 import models as main_models
from darabonba.model import DaraModel

class ChatRequest(DaraModel):
    def __init__(
        self,
        communication: main_models.ChatRequestCommunication = None,
        data: main_models.ChatRequestData = None,
        params: main_models.ChatRequestParams = None,
    ):
        # 必填。填写 requestId、sessionId 和 historyOwner。未绑定固定应用时还要填写 appId。
        self.communication = communication
        # 必填对象，仅接受 messages。没有默认值。
        self.data = data
        # 可选。建议显式填写布尔值 responseStreaming。enableThinking 控制深度思考。专业版普通对话可省略 medQa 和 studyQa，系统根据问题选择医疗问答或学习辅导。将对应开关设为 false 可关闭该能力。指定学习 Agent 需另获授权。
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
        # 可选。使用精确字符串 debug_level=DEBUG1 请求联调诊断。公开诊断结果产生时可在 data.debug 中读取，字段允许缺省。
        self.debug = debug
        # 可选。使用字符串 "true" 或 "false"。普通对话推荐使用布尔参数 enableThinking，同时传入时以 enableThinking 为准。
        self.deepthink = deepthink
        # 普通对话省略此字段。如已获授权，可填 study_qa 指定学习 Agent。未获授权时返回 HTTP 403 和 PERMISSION_ERROR。直接调用医疗服务请使用千问健康的 MedicalAgentChat。
        self.direct_agent = direct_agent
        # 可选布尔值，所选 Agent 已开放时控制图文混排输出。网关保留并下传；缺省行为与支持的卡片类型按 Agent 契约，不假定统一默认。公开消息和卡片仍按 mimeType/metaData 解析。
        self.enable_text_image_mixed = enable_text_image_mixed
        # 可选，支持情况、范围、缺省和组合约束由所选 Agent 决定；网关不虚构统一默认。
        self.max_tokens = max_tokens
        # 可选。开通语音输出后，传布尔值 true 朗读回答。传 false 或省略时不请求音频。
        self.output_audio = output_audio
        # 建议显式填写 JSON 布尔值。false 返回完整 JSON，true 返回 SSE。省略时，若服务收到的 Accept 包含 text/event-stream 或 X-DashScope-SSE 为 enable，则返回 SSE，否则返回完整 JSON。
        self.response_streaming = response_streaming
        # 可选，支持情况、范围、缺省和组合约束由所选 Agent 决定；网关不虚构统一默认。
        self.temperature = temperature
        # 可选，支持情况、范围、缺省和组合约束由所选 Agent 决定；网关不虚构统一默认。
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
        # 必填非空数组。GATEWAY 每轮只传本轮 user 消息。CLIENT 可先传成对的 user 和 assistant 历史消息，再附本轮 user 消息。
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
        # 必填。文本可直接传字符串，也可使用 type=text 的内容块并填写 text。已开通图片输入时，使用 type=image_url 的内容块并填写 imageUrl。图片引用可用非空字符串或仅含 url 的对象，取值为服务可访问的 HTTPS 图片地址或完整 Base64 Data URL。兼容 type=image 和同名 image 字段。每块只填写 type 和对应的内容字段，assistant 历史仅接受文本。已确认所用 Agent 开通文件输入时，按该 Agent 的接入约定提供文件 URL。图片示例见附录 A。
        self.content = content
        # 必填，仅 user 或 assistant，区分大小写。两种托管模式都以本轮 user 结尾；不接受 system、tool、未知角色或连续两条 user。assistant 只能是文本历史。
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
        # 条件必填。凭据已绑定固定应用时可省略，填写时须与绑定值一致。未绑定时必填。若凭据限制了可用应用，请填写已获授权的应用标识，否则可自行命名。使用非空字符串，最长 256 个 UTF-16 代码单元，首尾不能有空白字符，不能含控制字符。
        self.app_id = app_id
        # 可选字符串，省略不补值，原样传递；允许空串，不接受 null 或非字符串。例 customer-service。不作为可信鉴权身份。
        self.app_scene = app_scene
        # 必填。GATEWAY 表示服务管理历史，CLIENT 表示您自行提供历史。同一会话保持一致。
        self.history_owner = history_owner
        # 必填。与请求头 X-Request-Id 使用同一个值。限 1–128 位英文字母、数字、点、下划线和连字符，不含冒号。不能以 gw-ingress- 开头。
        self.request_id = request_id
        # 必填。首次调用自行生成，同一会话续聊时复用。限 1–128 位英文字母、数字、点、下划线和连字符，不含冒号。
        self.session_id = session_id
        # 可选对象，省略用户身份保持匿名，不因配置用户映射而必填。显式用户值按凭据绑定/委托规则校验；其他字段是可选上下文。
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
        # 可选字符串，最多 256 个 UTF-16 代码单元，不接受 null。纯文本请求传空字符串可通过网关校验。如果本轮或历史消息包含媒体，提供时须为非空白且不含控制字符的字符串。不使用时省略。例 device-001。
        self.device_id = device_id
        # 始终可省略，省略保持匿名且不启用用户记忆；不因配置了用户映射自动变成必填。显式提供按业务凭据的用户绑定/委托规则校验。不是阿里云 UID；非空、最长256字符、无首尾空白或控制字符。例 user-001。
        self.user_id = user_id
        # 可选字符串，省略不补值；客户声明的业务用户 IP，不用于替代网关识别的可信来源 IP。允许空串，不接受 null。例 192.0.2.10。
        self.user_ip = user_ip
        # 可选字符串，省略不补值；允许空串，不接受 null。例 示例用户。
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

