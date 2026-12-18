# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_qwenb2bmed20261218 import models as main_models
from darabonba.model import DaraModel

class MedicalModelInferenceRequest(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_scene: str = None,
        history_owner: str = None,
        request_id: str = None,
        session_id: str = None,
        user_info: main_models.MedicalModelInferenceRequestUserInfo = None,
        messages: List[main_models.MedicalModelInferenceRequestMessages] = None,
        model_name: str = None,
        output_audio: bool = None,
        response_streaming: bool = None,
    ):
        # 条件必填。凭据已绑定固定应用时可省略，填写时须与绑定值一致。未绑定时必填。若凭据限制了可用应用，请填写已获授权的应用标识，否则可自行命名。使用非空字符串，最长 256 个 UTF-16 代码单元，首尾不能有空白字符，不能含控制字符。
        self.app_id = app_id
        # 可选字符串，省略不补值，原样传递；不作为鉴权身份。
        self.app_scene = app_scene
        # 必填。GATEWAY 表示服务管理历史，CLIENT 表示您自行提供历史。同一会话保持一致。
        # 
        # This parameter is required.
        self.history_owner = history_owner
        # 必填。与请求头 X-Request-Id 使用同一个值。限 1–128 位英文字母、数字、点、下划线和连字符，不含冒号。不能以 gw-ingress- 开头。
        # 
        # This parameter is required.
        self.request_id = request_id
        # 必填。首次调用自行生成，同一会话续聊时复用。限 1–128 位英文字母、数字、点、下划线和连字符，不含冒号。
        # 
        # This parameter is required.
        self.session_id = session_id
        # 可选对象，省略用户身份保持匿名；显式提供时按凭据规则校验。
        self.user_info = user_info
        # 必填。按对话顺序提供非空消息数组，每项包含 role 和 content，最后一条为本轮 user 消息。
        # 
        # This parameter is required.
        self.messages = messages
        # 必填。Plus 填 med_qwen4-vl-125，Flash 填 qwen3-vl-32-fec7xzpvec。每次请求选择一个已开通的模型。取值区分大小写，首尾不能有空白字符。
        # 
        # This parameter is required.
        self.model_name = model_name
        # 可选。开通语音输出后，传布尔值 true 朗读回答。传 false 或省略时不请求音频。
        self.output_audio = output_audio
        # 建议显式填写 JSON 布尔值。false 返回完整 JSON，true 返回 SSE。省略时，若服务收到的 Accept 包含 text/event-stream 或 X-DashScope-SSE 为 enable，则返回 SSE，否则返回完整 JSON。
        self.response_streaming = response_streaming

    def validate(self):
        if self.user_info:
            self.user_info.validate()
        if self.messages:
            for v1 in self.messages:
                 if v1:
                    v1.validate()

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

        result['messages'] = []
        if self.messages is not None:
            for k1 in self.messages:
                result['messages'].append(k1.to_map() if k1 else None)

        if self.model_name is not None:
            result['modelName'] = self.model_name

        if self.output_audio is not None:
            result['outputAudio'] = self.output_audio

        if self.response_streaming is not None:
            result['responseStreaming'] = self.response_streaming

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
            temp_model = main_models.MedicalModelInferenceRequestUserInfo()
            self.user_info = temp_model.from_map(m.get('userInfo'))

        self.messages = []
        if m.get('messages') is not None:
            for k1 in m.get('messages'):
                temp_model = main_models.MedicalModelInferenceRequestMessages()
                self.messages.append(temp_model.from_map(k1))

        if m.get('modelName') is not None:
            self.model_name = m.get('modelName')

        if m.get('outputAudio') is not None:
            self.output_audio = m.get('outputAudio')

        if m.get('responseStreaming') is not None:
            self.response_streaming = m.get('responseStreaming')

        return self

class MedicalModelInferenceRequestMessages(DaraModel):
    def __init__(
        self,
        content: Any = None,
        role: str = None,
    ):
        # 必填。首次调试可传非空文本，其他内容类型须符合所选服务的授权和格式要求。
        # 
        # This parameter is required.
        self.content = content
        # 必填。本轮消息填 user，历史消息按对话顺序填写 user 或 assistant。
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

class MedicalModelInferenceRequestUserInfo(DaraModel):
    def __init__(
        self,
        device_id: str = None,
        user_id: str = None,
        user_ip: str = None,
        user_name: str = None,
    ):
        # 可选字符串，最多 256 个 UTF-16 代码单元；媒体请求实际填写时须非空白且不含控制字符。
        self.device_id = device_id
        # 可选，非空且最多 256 个 UTF-16 代码单元，首尾无空白且不含控制字符。
        self.user_id = user_id
        # 可选字符串，省略不补值。
        self.user_ip = user_ip
        # 可选字符串，省略不补值。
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

