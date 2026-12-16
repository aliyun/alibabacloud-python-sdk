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
        media_processing: str = None,
        model: str = None,
        n: int = None,
        output: str = None,
        resolution: str = None,
        scene: str = None,
        user_data: str = None,
    ):
        # The aspect ratio. Valid values: 16:9 (default), 9:16, 4:3, 3:4, and 1:1.
        self.aspect_ratio = aspect_ratio
        # The idempotency parameter. A unique, case-sensitive, 32-character random string. This parameter ensures that the request is completed no more than once, preventing duplicate operations caused by multiple retries.
        self.client_token = client_token
        # The output duration. Valid values: 4 to 30 seconds. Default value: 5 seconds.
        self.duration = duration
        # The task input. Required. A JSON string that contains the following fields:
        # - Prompt: string. Required. The prompt.
        # - Medias: The media list.
        #   - When JobType is set to image_to_video, this parameter is required and only one media item is needed.
        #   - When JobType is set to first_last_frame, this parameter is required and exactly two media items are needed.
        #   - When JobType is set to reference_to_video, this parameter is required and up to 9 media items are allowed (Wonder-Pro/Wonder-Standard: up to 15; Wonder-Ultra: up to 50; Wonder-Ultra: up to 20).
        # > The Media structure contains the following fields: Type, the media type, string, valid values are `image`, `video`, and `audio`; URL, the media download URL, string; MediaId, the media asset ID, string.
        # >
        self.input = input
        # The task feature parameters. A JSON string that contains the following fields:
        # - EnableAudio: boolean. Optional. Specifies whether to output audio. Valid values: true and false.
        # - Watermark: boolean. Optional. Specifies whether to include a watermark. Valid values: true (the generated video contains an "AI-generated" watermark in the lower-right corner) and false (the generated video does not contain a watermark).
        # - PostProcessing: object. The post-processing feature switch. This object contains the EnableSubtitleRemoval field, which is a boolean. Valid values for EnableSubtitleRemoval: true (enable subtitle removal) and false (disable subtitle removal).
        # - OutputFormat: string. Optional. The output format. Valid values: mov and mp4 (valid only for Wonder-Ultra and Wonder-Ultra-Flash).
        self.job_parameters = job_parameters
        # The task type. Required. Valid values:
        # - text_to_video: text-to-video
        # - image_to_video: image-to-video
        # - first_last_frame: video generation from first and last frames
        # - reference_to_video: reference-to-video
        # - video_extend: video extension (valid only for Wonder-Ultra and Wonder-Ultra-Flash)
        # - video_edit: video editing (valid only for Wonder-Ultra and Wonder-Ultra-Flash)
        self.job_type = job_type
        # The media processing configuration.
        self.media_processing = media_processing
        # The model name. Required. Valid values:
        # - Wonder-Ultra
        # - Wonder-Ultra-Flash
        # - Wonder-Pro
        # - Wonder-Standard
        self.model = model
        # The number of outputs. Valid values: 1 to 4. Default value: 1.
        self.n = n
        # The output configuration as a JSON string. OssUri specifies the optional OSS output directory for the customer. If this parameter is not specified, a signed URL for the service-generated artifact is returned.
        self.output = output
        # The resolution. Valid values:
        # - 1080P
        # - 720P (default)
        # - 480P
        self.resolution = resolution
        # The scene type. Valid values: `general`.
        self.scene = scene
        # The user-defined parameter. A JSON-formatted string that is returned as-is in the callback result. The system reserves the NotifyAddress field, which specifies the callback URL. The system sends a callback to this URL after the task is completed.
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

        if self.media_processing is not None:
            result['MediaProcessing'] = self.media_processing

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

        if m.get('MediaProcessing') is not None:
            self.media_processing = m.get('MediaProcessing')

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

