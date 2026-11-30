# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_qwencreate20261120 import models as main_models
from darabonba.model import DaraModel

class CreateVideoTaskRequest(DaraModel):
    def __init__(
        self,
        input: main_models.CreateVideoTaskRequestInput = None,
        model: str = None,
        parameters: main_models.CreateVideoTaskRequestParameters = None,
    ):
        # The input for video generation. You must provide at least the prompt parameter, the media parameter, or both.
        # 
        # This parameter is required.
        self.input = input
        # The identifier of the video generation model. Valid values: `c_qwen_video`, `c_qwen_video_lite`, and `c_qwen_video_turbo`. You must also specify parameters.resolution.
        # 
        # This parameter is required.
        self.model = model
        # The optional video generation parameters used to set the target duration and the resolution supported by the model.
        self.parameters = parameters

    def validate(self):
        if self.input:
            self.input.validate()
        if self.parameters:
            self.parameters.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.input is not None:
            result['input'] = self.input.to_map()

        if self.model is not None:
            result['model'] = self.model

        if self.parameters is not None:
            result['parameters'] = self.parameters.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('input') is not None:
            temp_model = main_models.CreateVideoTaskRequestInput()
            self.input = temp_model.from_map(m.get('input'))

        if m.get('model') is not None:
            self.model = m.get('model')

        if m.get('parameters') is not None:
            temp_model = main_models.CreateVideoTaskRequestParameters()
            self.parameters = temp_model.from_map(m.get('parameters'))

        return self

class CreateVideoTaskRequestParameters(DaraModel):
    def __init__(
        self,
        ai_watermark: bool = None,
        brand_watermark: bool = None,
        duration: int = None,
        resolution: str = None,
    ):
        # Specifies whether to add an AI watermark to the output video. Set to `true` to enable, or set to `false` or omit to disable. This can be enabled simultaneously with brandWatermark.
        self.ai_watermark = ai_watermark
        # Specifies whether to add a brand watermark to the output video. Set to `true` to enable, or set to `false` or omit to disable. This can be enabled simultaneously with aiWatermark.
        self.brand_watermark = brand_watermark
        # The target video duration in seconds. Default value: 5. You can specify an integer from 2 to 30, or specify `-1` to let the model determine the duration.
        self.duration = duration
        # The target video resolution. This parameter is required by the server. `c_qwen_video` and `c_qwen_video_turbo` support `480P`, `720P`, and `1080P`. `c_qwen_video_lite` supports `720P` and `1080P`.
        self.resolution = resolution

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_watermark is not None:
            result['aiWatermark'] = self.ai_watermark

        if self.brand_watermark is not None:
            result['brandWatermark'] = self.brand_watermark

        if self.duration is not None:
            result['duration'] = self.duration

        if self.resolution is not None:
            result['resolution'] = self.resolution

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiWatermark') is not None:
            self.ai_watermark = m.get('aiWatermark')

        if m.get('brandWatermark') is not None:
            self.brand_watermark = m.get('brandWatermark')

        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('resolution') is not None:
            self.resolution = m.get('resolution')

        return self

class CreateVideoTaskRequestInput(DaraModel):
    def __init__(
        self,
        media: List[main_models.CreateVideoTaskRequestInputMedia] = None,
        prompt: str = None,
    ):
        # The list of reference media. For each item, use the type parameter to specify the media purpose and the url parameter to specify the file address. This parameter can be omitted when using text-only generation.
        self.media = media
        # The description of the desired scenes, actions, or shots to generate. The maximum length is 5,000 characters. This parameter is required if no reference media is provided.
        self.prompt = prompt

    def validate(self):
        if self.media:
            for v1 in self.media:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['media'] = []
        if self.media is not None:
            for k1 in self.media:
                result['media'].append(k1.to_map() if k1 else None)

        if self.prompt is not None:
            result['prompt'] = self.prompt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.media = []
        if m.get('media') is not None:
            for k1 in m.get('media'):
                temp_model = main_models.CreateVideoTaskRequestInputMedia()
                self.media.append(temp_model.from_map(k1))

        if m.get('prompt') is not None:
            self.prompt = m.get('prompt')

        return self

class CreateVideoTaskRequestInputMedia(DaraModel):
    def __init__(
        self,
        type: str = None,
        url: str = None,
    ):
        # The purpose of the media. Valid values: `first_frame` for the first frame image, `last_frame` for the last frame image, `reference_image` for the reference image, `reference_video` for the reference video, and `reference_audio` for the reference audio.
        self.type = type
        # The public HTTP or HTTPS URL of the reference media item. The file content must match the media purpose specified by the type parameter.
        self.url = url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.type is not None:
            result['type'] = self.type

        if self.url is not None:
            result['url'] = self.url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('url') is not None:
            self.url = m.get('url')

        return self

