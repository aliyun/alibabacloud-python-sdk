# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_aiad20261022 import models as main_models
from darabonba.model import DaraModel

class SubmitAiGenerationWithSuperResolutionJobRequest(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        client_token: str = None,
        duration: int = None,
        input_assets: List[main_models.SubmitAiGenerationWithSuperResolutionJobRequestInputAssets] = None,
        job_params: main_models.SubmitAiGenerationWithSuperResolutionJobRequestJobParams = None,
        job_type: str = None,
        model: str = None,
        prompt: str = None,
        resolution: str = None,
        super_resolution: main_models.SubmitAiGenerationWithSuperResolutionJobRequestSuperResolution = None,
    ):
        # The aspect ratio of the original video. A value of adaptive indicates an adaptive aspect ratio. If omitted, the default value of the selected model is used.
        self.aspect_ratio = aspect_ratio
        # The idempotency token. It can contain up to 128 characters and cannot contain control characters. Reuse the original value when retrying. Even if other parameters change, the same token still returns the job ID of the first submission. Use a new value when creating a new job.
        self.client_token = client_token
        # The duration of the original video, in seconds. The HappyWan series supports 2 to 45 seconds, and the Wan 3.0 series supports 2 to 30 seconds. The specific value range and default value depend on the selected model and generation method.
        self.duration = duration
        # The list of input materials. Do not pass this parameter for text_to_video. Pass one first-frame image for image_to_video. Pass one first-frame image and one last-frame image for first_last_frame. Pass 1 to 20 reference materials in total for reference_to_video. The maximum number of each type depends on the model.
        self.input_assets = input_assets
        # The generation parameters for the original video. The HappyWan series supports EnableAudio and Watermark. The Wan 3.0 series also supports Seed and PromptExtend.
        self.job_params = job_params
        # The generation method for the original video. Provide the corresponding InputAssets materials based on the selected method.
        # 
        # This parameter is required.
        self.job_type = job_type
        # The model used to generate the original video. Valid values: happywan, happywan-prime, wan3.0-video, and wan3.0-video-prime. The available models and their supported generation methods depend on the current environment.
        # 
        # This parameter is required.
        self.model = model
        # The prompt used to generate the video. It cannot be entirely blank and can contain up to 10,000 characters.
        # 
        # This parameter is required.
        self.prompt = prompt
        # The resolution of the original video. Valid values: 480P, 720P, and 1080P. If omitted, the default value for the selected model and generation method is used.
        self.resolution = resolution
        # The parameters for performing super-resolution on the generated video. TargetResolution must be specified.
        # 
        # This parameter is required.
        self.super_resolution = super_resolution

    def validate(self):
        if self.input_assets:
            for v1 in self.input_assets:
                 if v1:
                    v1.validate()
        if self.job_params:
            self.job_params.validate()
        if self.super_resolution:
            self.super_resolution.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aspect_ratio is not None:
            result['AspectRatio'] = self.aspect_ratio

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.duration is not None:
            result['Duration'] = self.duration

        result['InputAssets'] = []
        if self.input_assets is not None:
            for k1 in self.input_assets:
                result['InputAssets'].append(k1.to_map() if k1 else None)

        if self.job_params is not None:
            result['JobParams'] = self.job_params.to_map()

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.model is not None:
            result['Model'] = self.model

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.super_resolution is not None:
            result['SuperResolution'] = self.super_resolution.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AspectRatio') is not None:
            self.aspect_ratio = m.get('AspectRatio')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        self.input_assets = []
        if m.get('InputAssets') is not None:
            for k1 in m.get('InputAssets'):
                temp_model = main_models.SubmitAiGenerationWithSuperResolutionJobRequestInputAssets()
                self.input_assets.append(temp_model.from_map(k1))

        if m.get('JobParams') is not None:
            temp_model = main_models.SubmitAiGenerationWithSuperResolutionJobRequestJobParams()
            self.job_params = temp_model.from_map(m.get('JobParams'))

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('SuperResolution') is not None:
            temp_model = main_models.SubmitAiGenerationWithSuperResolutionJobRequestSuperResolution()
            self.super_resolution = temp_model.from_map(m.get('SuperResolution'))

        return self

class SubmitAiGenerationWithSuperResolutionJobRequestSuperResolution(DaraModel):
    def __init__(
        self,
        algo_type: str = None,
        strength: str = None,
        target_resolution: int = None,
    ):
        # The super-resolution algorithm. A value of standard indicates the standard algorithm, and pro indicates the professional enhancement algorithm. Default value: pro.
        self.algo_type = algo_type
        # The enhancement strength. This parameter is optional only when AlgoType is set to pro. Valid values: low, mid, and high. Default value: mid. Omit this parameter when standard is used.
        self.strength = strength
        # The number of pixels for the short side of the final video. This parameter is required. Valid values: 720, 1080, 1440, 2160, and 4320. For example, pass 2160 for a 16:9 4K video.
        # 
        # This parameter is required.
        self.target_resolution = target_resolution

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.algo_type is not None:
            result['AlgoType'] = self.algo_type

        if self.strength is not None:
            result['Strength'] = self.strength

        if self.target_resolution is not None:
            result['TargetResolution'] = self.target_resolution

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AlgoType') is not None:
            self.algo_type = m.get('AlgoType')

        if m.get('Strength') is not None:
            self.strength = m.get('Strength')

        if m.get('TargetResolution') is not None:
            self.target_resolution = m.get('TargetResolution')

        return self

class SubmitAiGenerationWithSuperResolutionJobRequestJobParams(DaraModel):
    def __init__(
        self,
        enable_audio: bool = None,
        prompt_extend: bool = None,
        seed: int = None,
        watermark: bool = None,
    ):
        # Specifies whether to generate audio.
        self.enable_audio = enable_audio
        # Specifies whether to automatically expand the prompt. This parameter applies only to the Wan 3.0 series and is enabled by default.
        self.prompt_extend = prompt_extend
        # The random seed. This parameter applies only to the Wan 3.0 series.
        self.seed = seed
        # Specifies whether to add the watermark of the generation model. This setting does not change the watermark rules of the platform.
        self.watermark = watermark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_audio is not None:
            result['EnableAudio'] = self.enable_audio

        if self.prompt_extend is not None:
            result['PromptExtend'] = self.prompt_extend

        if self.seed is not None:
            result['Seed'] = self.seed

        if self.watermark is not None:
            result['Watermark'] = self.watermark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableAudio') is not None:
            self.enable_audio = m.get('EnableAudio')

        if m.get('PromptExtend') is not None:
            self.prompt_extend = m.get('PromptExtend')

        if m.get('Seed') is not None:
            self.seed = m.get('Seed')

        if m.get('Watermark') is not None:
            self.watermark = m.get('Watermark')

        return self

class SubmitAiGenerationWithSuperResolutionJobRequestInputAssets(DaraModel):
    def __init__(
        self,
        index: int = None,
        media_id: str = None,
        slot: str = None,
        upload_record_id: str = None,
    ):
        # The serial number of the material, which must be a non-negative integer. Serial numbers under the same Slot cannot be duplicated.
        # 
        # This parameter is required.
        self.index = index
        # The ID of the registered and accessible material. Pass the media asset ID. Do not use a URL instead.
        # 
        # This parameter is required.
        self.media_id = media_id
        # The purpose of the material. Use first_frame and last_frame for the first and last frames, respectively. Use reference_image, reference_video, and reference_audio for reference images, videos, and audio, respectively.
        # 
        # This parameter is required.
        self.slot = slot
        # The upload record ID. If specified, it must correspond to the MediaId of this item.
        self.upload_record_id = upload_record_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.index is not None:
            result['Index'] = self.index

        if self.media_id is not None:
            result['MediaId'] = self.media_id

        if self.slot is not None:
            result['Slot'] = self.slot

        if self.upload_record_id is not None:
            result['UploadRecordId'] = self.upload_record_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Index') is not None:
            self.index = m.get('Index')

        if m.get('MediaId') is not None:
            self.media_id = m.get('MediaId')

        if m.get('Slot') is not None:
            self.slot = m.get('Slot')

        if m.get('UploadRecordId') is not None:
            self.upload_record_id = m.get('UploadRecordId')

        return self

