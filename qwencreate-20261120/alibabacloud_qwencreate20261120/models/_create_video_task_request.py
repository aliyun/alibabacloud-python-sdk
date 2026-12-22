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
        # The video generation input. You must provide at least one of the text prompt (prompt) or the reference media (media). You can also provide both.
        # 
        # This parameter is required.
        self.input = input
        # The required model name. Valid values: c_qwen_video, c_qwen_video_lite, c_qwen_video_turbo, c_qwen_video_1.0, and c_qwen_video_turbo_1.0.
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
        audio: bool = None,
        brand_watermark: bool = None,
        duration: int = None,
        output_format: str = None,
        ratio: str = None,
        reference_task_type: str = None,
        resolution: str = None,
        return_last_frame: bool = None,
        seed: int = None,
    ):
        # Specifies whether to add an AI watermark to the output video. Set this parameter to true to enable the feature, or set it to false or leave it empty to disable the feature. This feature can be enabled simultaneously with brandWatermark.
        self.ai_watermark = ai_watermark
        # Specifies whether to generate audio. Default value: true. A value of true indicates that audio is generated, and a value of false indicates that audio is not generated.
        self.audio = audio
        # Specifies whether to add a brand watermark to the output video. Set this parameter to true to enable the feature, or set it to false or leave it empty to disable the feature. This feature can be enabled simultaneously with aiWatermark.
        self.brand_watermark = brand_watermark
        # The video duration in seconds. For c_qwen_video, c_qwen_video_lite, and c_qwen_video_turbo, valid values are integers from 2 to 30, and the default value is 5. For c_qwen_video_1.0 and c_qwen_video_turbo_1.0, valid values are integers from 2 to 45, and the default value is -1. For all models, you can set this parameter to -1 to enable smart duration.
        self.duration = duration
        # The video output format. Valid values: mp4 and mov. This parameter is supported only by c_qwen_video_1.0 and c_qwen_video_turbo_1.0.
        self.output_format = output_format
        # The video aspect ratio. Valid values: adaptive, 16:9, 9:16, 4:3, 3:4, and 1:1. c_qwen_video_1.0 and c_qwen_video_turbo_1.0 also support 21:9.
        self.ratio = ratio
        # The reference task type. Valid values: auto (default), reference (reference generation), edit (editing), and extend (extension). This parameter is supported only by c_qwen_video_1.0 and c_qwen_video_turbo_1.0.
        self.reference_task_type = reference_task_type
        # The output resolution. Default value: 1080P. c_qwen_video_lite supports 720P and 1080P. Other models support 480P, 720P, and 1080P.
        self.resolution = resolution
        # Specifies whether to return the last frame image. Default value: false. This parameter is supported only by c_qwen_video_1.0 and c_qwen_video_turbo_1.0.
        self.return_last_frame = return_last_frame
        # The random seed. Valid values are integers from 0 to 2147483647.
        self.seed = seed

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ai_watermark is not None:
            result['aiWatermark'] = self.ai_watermark

        if self.audio is not None:
            result['audio'] = self.audio

        if self.brand_watermark is not None:
            result['brandWatermark'] = self.brand_watermark

        if self.duration is not None:
            result['duration'] = self.duration

        if self.output_format is not None:
            result['outputFormat'] = self.output_format

        if self.ratio is not None:
            result['ratio'] = self.ratio

        if self.reference_task_type is not None:
            result['referenceTaskType'] = self.reference_task_type

        if self.resolution is not None:
            result['resolution'] = self.resolution

        if self.return_last_frame is not None:
            result['returnLastFrame'] = self.return_last_frame

        if self.seed is not None:
            result['seed'] = self.seed

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('aiWatermark') is not None:
            self.ai_watermark = m.get('aiWatermark')

        if m.get('audio') is not None:
            self.audio = m.get('audio')

        if m.get('brandWatermark') is not None:
            self.brand_watermark = m.get('brandWatermark')

        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('outputFormat') is not None:
            self.output_format = m.get('outputFormat')

        if m.get('ratio') is not None:
            self.ratio = m.get('ratio')

        if m.get('referenceTaskType') is not None:
            self.reference_task_type = m.get('referenceTaskType')

        if m.get('resolution') is not None:
            self.resolution = m.get('resolution')

        if m.get('returnLastFrame') is not None:
            self.return_last_frame = m.get('returnLastFrame')

        if m.get('seed') is not None:
            self.seed = m.get('seed')

        return self

class CreateVideoTaskRequestInput(DaraModel):
    def __init__(
        self,
        media: List[main_models.CreateVideoTaskRequestInputMedia] = None,
        prompt: str = None,
    ):
        # The list of reference media. For each item, use type to specify the media purpose and url to specify the file address. This parameter can be omitted when using text-only generation.
        self.media = media
        # The description of the desired scene, action, or camera shot to generate. This parameter is required when no reference media is provided.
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
        # The purpose of the media. Valid values: first_frame (first frame image), last_frame (last frame image), reference_image (reference image), reference_video (reference video), and reference_audio (reference audio).
        self.type = type
        # The public HTTP or HTTPS URL of the reference media. The file content must match the media purpose specified by type.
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

