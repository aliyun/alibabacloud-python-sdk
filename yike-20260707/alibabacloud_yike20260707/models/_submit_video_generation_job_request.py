# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitVideoGenerationJobRequest(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        client_token: str = None,
        duration: str = None,
        input: str = None,
        job_parameters: str = None,
        job_type: str = None,
        model: str = None,
        n: int = None,
        output: str = None,
        resolution: str = None,
        scene: str = None,
        user_data: str = None,
    ):
        # The aspect ratio. Valid values: 16:9 (default), 9:16, 4:3, 3:4, and 1:1.
        self.aspect_ratio = aspect_ratio
        # The idempotency parameter. A unique, case-sensitive, 32-character random string used to ensure that the request is completed only once and to avoid duplicate operations caused by multiple retries.
        self.client_token = client_token
        # The output duration. Valid values: 4 to 30 seconds. Default value: 5 seconds.
        self.duration = duration
        # The task input. Required. A JSON string that contains the following fields:
        # - Prompt: String. Required. The prompt.
        # - Medias: The media list.
        #   - When JobType is set to image_to_video, this field is required and only one media file is needed.
        #   - When JobType is set to first_last_frame, this field is required and exactly two media files are needed.
        #   - When JobType is set to reference_to_video, this field is required and up to 9 media files are supported (Wonder-Pro and Wonder-Standard: up to 15; Wonder-Ultra: up to 50; Wonder-Ultra: up to 20).
        # The Media structure contains the following fields: Type (String, the media type, valid values are image, video, and audio), URL (String, the download URL of the media), and MediaId (String, the media asset ID).
        self.input = input
        # The job feature parameters. A JSON string that contains the following fields:
        # - EnableAudio: Boolean. Optional. Specifies whether to output audio. Valid values: true and false.
        # - Watermark: Boolean. Optional. Specifies whether to include a watermark. Valid values: true (the video contains an "AI-generated" watermark in the lower-right corner) and false (the generated video does not contain a watermark).
        # - PostProcessing: Object. The post-processing feature switch. It contains EnableSubtitleRemoval (Boolean, true to enable subtitle removal, and false to disable it).
        # - OutputFormat: String. Optional. Valid values: mov and mp4 (valid only for Wonder-Ultra and Wonder-Ultra-Flash).
        self.job_parameters = job_parameters
        # The job type. Required. Valid values:
        # - text_to_video: Text-to-video.
        # - image_to_video: Image-to-video.
        # - first_last_frame: First-and-last-frame-to-video.
        # - reference_to_video: Reference-to-video.
        # - video_extend: Video extension (valid only for Wonder-Ultra and Wonder-Ultra-Flash).
        # - video_edit: Video editing (valid only for Wonder-Ultra and Wonder-Ultra-Flash).
        self.job_type = job_type
        # The model name. Required. Valid values:
        # - Wonder-Ultra
        # - Wonder-Ultra-Flash
        # - Wonder-Pro
        # - Wonder-Standard
        self.model = model
        # The number of outputs. Valid values: 1 to 4. Default value: 1.
        self.n = n
        # The output configuration JSON string. OssUri is the optional Object Storage Service (OSS) output directory for the customer. If not specified, a signed URL for the service-generated artifact is returned.
        self.output = output
        # The resolution. Valid values:
        # - 1080P
        # - 720P (default)
        # - 480P
        self.resolution = resolution
        # The scene type. Currently, only general is supported.
        self.scene = scene
        # The user-defined parameters. A JSON-formatted string that is returned as-is in the callback result. The system reserved field NotifyAddress specifies the callback URL. The system calls back this URL after the task is completed.
        self.user_data = user_data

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

        if self.input is not None:
            result['Input'] = self.input

        if self.job_parameters is not None:
            result['JobParameters'] = self.job_parameters

        if self.job_type is not None:
            result['JobType'] = self.job_type

        if self.model is not None:
            result['Model'] = self.model

        if self.n is not None:
            result['N'] = self.n

        if self.output is not None:
            result['Output'] = self.output

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.scene is not None:
            result['Scene'] = self.scene

        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AspectRatio') is not None:
            self.aspect_ratio = m.get('AspectRatio')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('Input') is not None:
            self.input = m.get('Input')

        if m.get('JobParameters') is not None:
            self.job_parameters = m.get('JobParameters')

        if m.get('JobType') is not None:
            self.job_type = m.get('JobType')

        if m.get('Model') is not None:
            self.model = m.get('Model')

        if m.get('N') is not None:
            self.n = m.get('N')

        if m.get('Output') is not None:
            self.output = m.get('Output')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('Scene') is not None:
            self.scene = m.get('Scene')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

