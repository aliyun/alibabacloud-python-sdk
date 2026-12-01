# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitASRJobRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        duration: str = None,
        editing_config: str = None,
        input_file: str = None,
        start_time: str = None,
        title: str = None,
        user_data: str = None,
    ):
        # The job description. The maximum length is 128 bytes.
        self.description = description
        # The duration.
        self.duration = duration
        # The audio speech-to-text configuration:
        # 
        # - HotwordLibraryIdList: the list of hotword library IDs. Currently, only one hotword library ID can be passed. Support for multiple hotword library IDs is planned for the future.
        # - SentenceMaxLength: the maximum length of each sentence in the output result. Type: int.
        # - EnableSemanticSentenceDetection: specifies whether to segment sentences in the output result based on semantics. Type: bool. Default value: false.
        self.editing_config = editing_config
        # The input configuration. OSS URLs and content library material IDs are supported.
        self.input_file = input_file
        # The start time.
        self.start_time = start_time
        # The job title. The maximum length is 128 bytes.
        self.title = title
        # The custom settings. You can pass in customer business information, such as the business environment and job information, in JSON string format.
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.editing_config is not None:
            result['EditingConfig'] = self.editing_config

        if self.input_file is not None:
            result['InputFile'] = self.input_file

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.title is not None:
            result['Title'] = self.title

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('EditingConfig') is not None:
            self.editing_config = m.get('EditingConfig')

        if m.get('InputFile') is not None:
            self.input_file = m.get('InputFile')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

