# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitAudioProduceJobRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        editing_config: str = None,
        input_config: str = None,
        output_config: str = None,
        overwrite: bool = None,
        title: str = None,
        user_data: str = None,
    ):
        # The task description:
        # - The length cannot exceed 1,024 bytes.
        # - UTF-8 encoding.
        self.description = description
        # The audio production configuration:
        # - voice: The [voice type](https://help.aliyun.com/document_detail/449563.html).
        # - customizedVoice: The VoiceId for voice cloning.
        # - format: The output file format. Valid values: PCM, WAV, and MP3.
        # - volume: The volume. Valid values: 0 to 100. Default value: 50.
        # - speech_rate: The speech rate. Valid values: -500 to 500. Default value: 0.
        #     - [-500, 0, 500] corresponds to the speech rate multiplier range of [0.5, 1.0, 2.0].
        #     - The calculation method is as follows:
        #         - 0.8x speed: (1 - 1/0.8) / 0.002 = -125
        #         - 1.2x speed: (1 - 1/1.2) / 0.001 = 166
        #         - For speeds less than 1x, the 0.002 coefficient is used.
        #         - For speeds greater than 1x, the 0.001 coefficient is used.
        # - pitch_rate: The pitch. Valid values: -500 to 500. Default value: 0.
        # <notice>If both voice and customizedVoice are specified, customizedVoice takes precedence.</notice>
        # 
        # This parameter is required.
        self.editing_config = editing_config
        # The text content. A maximum of 10,000 Chinese characters are supported. [Speech Synthesis Markup Language (SSML)](https://help.aliyun.com/document_detail/2672807.html) is supported.
        # 
        # This parameter is required.
        self.input_config = input_config
        # The audio output configuration. For example, to store the output speech at http://my_bucket.oss-cn-shanghai.aliyuncs.com/target_audio.mp3, the parameter settings are as follows:
        # {
        #       "bucket": "my_bucket",
        #       "object": "target_audio"
        # }
        # 
        # This parameter is required.
        self.output_config = output_config
        # Specifies whether to overwrite existing OSS files.
        self.overwrite = overwrite
        # The task title. If not provided, a default title is automatically generated based on the date.
        # - The length cannot exceed 128 bytes.
        # - UTF-8 encoding.
        self.title = title
        # The custom settings in JSON format. The maximum length is 512 bytes. [Custom callback URL configuration](https://help.aliyun.com/document_detail/451631.html) is supported.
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

        if self.editing_config is not None:
            result['EditingConfig'] = self.editing_config

        if self.input_config is not None:
            result['InputConfig'] = self.input_config

        if self.output_config is not None:
            result['OutputConfig'] = self.output_config

        if self.overwrite is not None:
            result['Overwrite'] = self.overwrite

        if self.title is not None:
            result['Title'] = self.title

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EditingConfig') is not None:
            self.editing_config = m.get('EditingConfig')

        if m.get('InputConfig') is not None:
            self.input_config = m.get('InputConfig')

        if m.get('OutputConfig') is not None:
            self.output_config = m.get('OutputConfig')

        if m.get('Overwrite') is not None:
            self.overwrite = m.get('Overwrite')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

