# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class SetAIAgentVoiceprintRequest(DaraModel):
    def __init__(
        self,
        input: main_models.SetAIAgentVoiceprintRequestInput = None,
        voiceprint_id: str = None,
    ):
        # The input media.
        self.input = input
        # The unique identifier of a voiceprint. Generate this ID based on your business rules. Character length: 1-127.
        self.voiceprint_id = voiceprint_id

    def validate(self):
        if self.input:
            self.input.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['Input'] = self.input.to_map()

        if self.voiceprint_id is not None:
            result['VoiceprintId'] = self.voiceprint_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Input') is not None:
            temp_model = main_models.SetAIAgentVoiceprintRequestInput()
            self.input = temp_model.from_map(m.get('Input'))

        if m.get('VoiceprintId') is not None:
            self.voiceprint_id = m.get('VoiceprintId')

        return self

class SetAIAgentVoiceprintRequestInput(DaraModel):
    def __init__(
        self,
        data: str = None,
        format: str = None,
        type: str = None,
    ):
        # The access URL.
        self.data = data
        # The audio file type. Only wav is supported.
        self.format = format
        # The access type of the audio media. The system verifies file accessibility through HEAD/GET requests. Valid values:
        # 
        # - url: an HTTP URL of the audio file.
        # - oss: Alibaba Cloud OSS object storage. The following formats are supported:
        #   1. OSS URI format: oss://bucket-name/object-key
        # 
        #      Example: oss://my-bucket/audio/sample.wav
        #   
        #   2. OSS public endpoint: http(s)://${bucket}.oss-${region}.aliyuncs.com/${object}
        # 
        #      Example: https://my-bucket.oss-cn-hangzhou.aliyuncs.com/audio/sample.wav
        # 
        # > The OSS bucket must be in the same region as the service. Otherwise, access fails.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.format is not None:
            result['Format'] = self.format

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('Format') is not None:
            self.format = m.get('Format')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

