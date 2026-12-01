# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ice20201109 import models as main_models
from darabonba.model import DaraModel

class SubmitLiveTranscodeJobRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        start_mode: int = None,
        stream_input: main_models.SubmitLiveTranscodeJobRequestStreamInput = None,
        template_id: str = None,
        timed_config: main_models.SubmitLiveTranscodeJobRequestTimedConfig = None,
        transcode_output: main_models.SubmitLiveTranscodeJobRequestTranscodeOutput = None,
    ):
        # The name of the task.
        # 
        # This parameter is required.
        self.name = name
        # The start mode. Valid values:
        # 
        # - 0: Starts the task immediately.
        # - 1: Starts the task at a scheduled time.
        # 
        # This parameter is required.
        self.start_mode = start_mode
        # The stream input information.
        # 
        # This parameter is required.
        self.stream_input = stream_input
        # The ID of the template.
        # 
        # This parameter is required.
        self.template_id = template_id
        # The configuration of the scheduled task.
        # This parameter is required when StartMode is set to 1.
        self.timed_config = timed_config
        # The transcoding output information.
        # 
        # This parameter is required.
        self.transcode_output = transcode_output

    def validate(self):
        if self.stream_input:
            self.stream_input.validate()
        if self.timed_config:
            self.timed_config.validate()
        if self.transcode_output:
            self.transcode_output.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.name is not None:
            result['Name'] = self.name

        if self.start_mode is not None:
            result['StartMode'] = self.start_mode

        if self.stream_input is not None:
            result['StreamInput'] = self.stream_input.to_map()

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        if self.timed_config is not None:
            result['TimedConfig'] = self.timed_config.to_map()

        if self.transcode_output is not None:
            result['TranscodeOutput'] = self.transcode_output.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('StartMode') is not None:
            self.start_mode = m.get('StartMode')

        if m.get('StreamInput') is not None:
            temp_model = main_models.SubmitLiveTranscodeJobRequestStreamInput()
            self.stream_input = temp_model.from_map(m.get('StreamInput'))

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        if m.get('TimedConfig') is not None:
            temp_model = main_models.SubmitLiveTranscodeJobRequestTimedConfig()
            self.timed_config = temp_model.from_map(m.get('TimedConfig'))

        if m.get('TranscodeOutput') is not None:
            temp_model = main_models.SubmitLiveTranscodeJobRequestTranscodeOutput()
            self.transcode_output = temp_model.from_map(m.get('TranscodeOutput'))

        return self

class SubmitLiveTranscodeJobRequestTranscodeOutput(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        type: str = None,
    ):
        # The streaming domain name for ApsaraVideo Live.
        self.domain_name = domain_name
        # The type of the output stream.
        # LiveCenter: the URL generated based on the ApsaraVideo Live domain name.
        # 
        # > Currently, only LiveCenter is supported.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class SubmitLiveTranscodeJobRequestTimedConfig(DaraModel):
    def __init__(
        self,
        end_time: str = None,
        start_time: str = None,
    ):
        # The stop time of the transcoding task.
        # >Notice: The interval between the stop time and the current time cannot exceed 7 days.</notice>. The time is in ISO 8601 format and must be in UTC (ending with Z).
        self.end_time = end_time
        # The start time of the transcoding task.
        # >Notice: The interval between the start time and the current time cannot exceed 7 days.</notice>. The time is in ISO 8601 format and must be in UTC (ending with Z).
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class SubmitLiveTranscodeJobRequestStreamInput(DaraModel):
    def __init__(
        self,
        input_url: str = None,
        type: str = None,
    ):
        # The URL of the input stream.
        # 
        # This parameter is required.
        self.input_url = input_url
        # The type of the input stream. Only RTMP is supported.
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input_url is not None:
            result['InputUrl'] = self.input_url

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InputUrl') is not None:
            self.input_url = m.get('InputUrl')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

