# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitAiGenerationWithSuperResolutionJobShrinkRequest(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        client_token: str = None,
        duration: int = None,
        input_assets_shrink: str = None,
        job_params_shrink: str = None,
        job_type: str = None,
        model: str = None,
        prompt: str = None,
        resolution: str = None,
        super_resolution_shrink: str = None,
    ):
        # The aspect ratio of the original video. A value of adaptive indicates an adaptive aspect ratio. If omitted, the default value of the selected model is used.
        self.aspect_ratio = aspect_ratio
        # The idempotency token. It can contain up to 128 characters and cannot contain control characters. Reuse the original value when retrying. Even if other parameters change, the same token still returns the job ID of the first submission. Use a new value when creating a new job.
        self.client_token = client_token
        # The duration of the original video, in seconds. The HappyWan series supports 2 to 45 seconds, and the Wan 3.0 series supports 2 to 30 seconds. The specific value range and default value depend on the selected model and generation method.
        self.duration = duration
        # The list of input materials. Do not pass this parameter for text_to_video. Pass one first-frame image for image_to_video. Pass one first-frame image and one last-frame image for first_last_frame. Pass 1 to 20 reference materials in total for reference_to_video. The maximum number of each type depends on the model.
        self.input_assets_shrink = input_assets_shrink
        # The generation parameters for the original video. The HappyWan series supports EnableAudio and Watermark. The Wan 3.0 series also supports Seed and PromptExtend.
        self.job_params_shrink = job_params_shrink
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
        self.super_resolution_shrink = super_resolution_shrink

    def validate(self):
        pass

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

        if self.input_assets_shrink is not None:
            result['InputAssets'] = self.input_assets_shrink

        if self.job_params_shrink is not None:
            result['JobParams'] = self.job_params_shrink

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.model is not None:
            result['Model'] = self.model

        if self.prompt is not None:
            result['Prompt'] = self.prompt

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.super_resolution_shrink is not None:
            result['SuperResolution'] = self.super_resolution_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AspectRatio') is not None:
            self.aspect_ratio = m.get('AspectRatio')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('InputAssets') is not None:
            self.input_assets_shrink = m.get('InputAssets')

        if m.get('JobParams') is not None:
            self.job_params_shrink = m.get('JobParams')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('Prompt') is not None:
            self.prompt = m.get('Prompt')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('SuperResolution') is not None:
            self.super_resolution_shrink = m.get('SuperResolution')

        return self

