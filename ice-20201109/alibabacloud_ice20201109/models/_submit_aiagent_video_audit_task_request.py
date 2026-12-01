# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class SubmitAIAgentVideoAuditTaskRequest(DaraModel):
    def __init__(
        self,
        aiagent_id: str = None,
        audit_interval: int = None,
        callback_config: main_models.SubmitAIAgentVideoAuditTaskRequestCallbackConfig = None,
        capture_policies: List[main_models.SubmitAIAgentVideoAuditTaskRequestCapturePolicies] = None,
        input: main_models.SubmitAIAgentVideoAuditTaskRequestInput = None,
        user_data: str = None,
    ):
        # The ID of the AI agent.
        # 
        # This parameter is required.
        self.aiagent_id = aiagent_id
        # The moderation interval, in milliseconds. Valid values: 0 to 5000. Default value: 3000. If you set this parameter to 0, all captured frame data specified in CapturePolicies is sent to the large model in the corresponding agent at a time. If you set this parameter to a non-zero value, such as 3000, all captured frame data is sent to the large model in sequence at an interval of 3,000 milliseconds.
        self.audit_interval = audit_interval
        # The callback configuration.
        self.callback_config = callback_config
        # The array of moderation policies. Each policy generates a model result.
        # 
        # This parameter is required.
        self.capture_policies = capture_policies
        # The input file.
        # 
        # This parameter is required.
        self.input = input
        # The custom user data.
        self.user_data = user_data

    def validate(self):
        if self.callback_config:
            self.callback_config.validate()
        if self.capture_policies:
            for v1 in self.capture_policies:
                 if v1:
                    v1.validate()
        if self.input:
            self.input.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aiagent_id is not None:
            result['AIAgentId'] = self.aiagent_id

        if self.audit_interval is not None:
            result['AuditInterval'] = self.audit_interval

        if self.callback_config is not None:
            result['CallbackConfig'] = self.callback_config.to_map()

        result['CapturePolicies'] = []
        if self.capture_policies is not None:
            for k1 in self.capture_policies:
                result['CapturePolicies'].append(k1.to_map() if k1 else None)

        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AIAgentId') is not None:
            self.aiagent_id = m.get('AIAgentId')

        if m.get('AuditInterval') is not None:
            self.audit_interval = m.get('AuditInterval')

        if m.get('CallbackConfig') is not None:
            temp_model = main_models.SubmitAIAgentVideoAuditTaskRequestCallbackConfig()
            self.callback_config = temp_model.from_map(m.get('CallbackConfig'))

        self.capture_policies = []
        if m.get('CapturePolicies') is not None:
            for k1 in m.get('CapturePolicies'):
                temp_model = main_models.SubmitAIAgentVideoAuditTaskRequestCapturePolicies()
                self.capture_policies.append(temp_model.from_map(k1))

        if m.get('Input') is not None:
            temp_model = main_models.SubmitAIAgentVideoAuditTaskRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class SubmitAIAgentVideoAuditTaskRequestInput(DaraModel):
    def __init__(
        self,
        media: str = None,
        type: str = None,
    ):
        # The information about the input file. OSS URLs are supported. The URL format is as follows:
        # 
        # http(s)://{BucketName}.{Endpoint}/{ObjectName}
        # 
        # Only OSS buckets in the same region as the service are supported. For example, the API service in the China (Shanghai) region supports only OSS buckets in the China (Shanghai) region.
        self.media = media
        # The input type. Valid values:
        # 
        # - OSS: the URL of an OSS file.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.media is not None:
            result['Media'] = self.media

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Media') is not None:
            self.media = m.get('Media')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class SubmitAIAgentVideoAuditTaskRequestCapturePolicies(DaraModel):
    def __init__(
        self,
        duration: int = None,
        frame_count: int = None,
        prompt: str = None,
        start_time: int = None,
    ):
        # The duration of a single frame capture, in seconds.
        self.duration = duration
        # The number of frames to capture.
        self.frame_count = frame_count
        # The text parameter used when you call the multimodal large model.
        self.prompt = prompt
        # The time when frame capture is triggered, in seconds.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.duration is not None:
            result['Duration'] = self.duration

        if self.frame_count is not None:
            result['FrameCount'] = self.frame_count

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('FrameCount') is not None:
            self.frame_count = m.get('FrameCount')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class SubmitAIAgentVideoAuditTaskRequestCallbackConfig(DaraModel):
    def __init__(
        self,
        token: str = None,
        url: str = None,
    ):
        # The authentication token for the callback.
        self.token = token
        # The URL where you want to receive callback notifications.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.token is not None:
            result['Token'] = self.token

        if self.url is not None:
            result['Url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Token') is not None:
            self.token = m.get('Token')

        if m.get('Url') is not None:
            self.url = m.get('Url')

        return self

