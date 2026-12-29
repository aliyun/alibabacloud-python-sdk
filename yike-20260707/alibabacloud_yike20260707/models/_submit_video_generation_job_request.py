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
        # The aspect ratio. Valid values: 16:9 (default), 9:16, 4:3, 3:4, 1:1, 21:9, and adaptive.
        # - Wonder-Select-*: adaptive is available only for video_edit and video_extend.
        # - kling-4.5-preview: This parameter can be set only for text-to-video tasks.
        self.aspect_ratio = aspect_ratio
        # The idempotency parameter. A unique, case-sensitive, 32-character random string. This parameter ensures that the request is completed only once and prevents duplicate operations caused by multiple retries.
        self.client_token = client_token
        # The output duration. Valid values: 4 to 15 seconds. Default value: 5 seconds.
        # - video_edit: Only -1 (adaptive) can be specified.
        # - Wonder-Ultra-*: Supports 4 to 30 seconds.
        # - Wonder-Select-*: Supports 2 to 45 seconds.
        # - kling-4.5-preview: Supports 3 to 45 seconds.
        self.duration = duration
        # The task input. Required. A JSON string that contains the following fields:
        # - Prompt: String. Required. The prompt.
        #   - For the Wonder-Select series, this field is required only for text-to-video tasks and optional for other tasks.
        #   - For kling-4.5-preview, this field is required only for text-to-video tasks and optional for other tasks.
        # - Medias: The media list.
        #   - When JobType is set to image_to_video, this field is required and only one media file is needed.
        #   - When JobType is set to first_last_frame, this field is required and exactly two media files are needed.
        #   - When JobType is set to last_frame, this field is required and only one media file is needed.
        #   - When JobType is set to reference_to_video, this field is required. A maximum of 9 media files are supported. For Wonder-Pro and Wonder-Standard, a maximum of 15 files are supported. For Wonder-Ultra, a maximum of 50 files are supported. For Wonder-Ultra-Flash, a maximum of 20 files are supported. For Wonder-Select-*, at least 1 file is required, with a maximum of 50 images, 10 videos, and 10 audio files. The duration of a single video must be between 2 and 45 seconds.
        # > The Media structure contains the following fields: Type, the media type, String. Valid values: image, video, and audio. URL, the media download URL, String. MediaId, the media asset ID, String.
        # >
        self.input = input
        # The task feature parameters. A JSON string that contains the following fields:
        # - EnableAudio: Bool. Optional. Specifies whether to output audio. Valid values: true and false.
        #   - kling-4.5-preview does not support the EnableAudio parameter.
        # - Watermark: Bool. Optional. Specifies whether to include a watermark. Valid values: true (the generated video contains an "AI-generated" watermark in the lower-right corner) and false (the generated video does not contain a watermark).
        # - OutputFormat: String. Optional. The output format. Valid values: mov and mp4. Valid only for Wonder-Ultra-* and Wonder-Select-*.
        # - ReturnLastFrame: Bool. Optional. Specifies whether to return the last frame. Valid values: true and false. Valid only for the Wonder series.
        self.job_parameters = job_parameters
        # The task type. Required. Valid values:
        # - text_to_video: Text-to-video.
        # - image_to_video: Image-to-video.
        # - first_last_frame: First and last frame-to-video.
        # - reference_to_video: Reference-to-video.
        # - video_extend: Video extension. Valid only for Wonder-Ultra-* and Wonder-Select-*.
        # - video_edit: Video editing. Valid only for Wonder-Ultra-* and Wonder-Select-*.
        # - last_frame: Last frame-to-video. Valid only for Wonder-Select-*.
        # - auto: All-purpose reference model. Valid only for Wonder-Select-*.
        # - draft_to_master: Draft-to-master. The Model parameter is not required.
        self.job_type = job_type
        # The media processing configuration. A JSON string that contains the following fields:
        # - EnableSubtitleRemoval: Bool. Specifies whether to remove subtitles. Valid values: true and false (default).
        # - EnableAudioRemoval: Array. Specifies whether to remove unexpected audio effects. Valid values: empty or `[]` (no processing), `["bgm"]` (remove background music), and `["sfx"]` (remove sound effects).
        self.media_processing = media_processing
        # The model name. Required. Valid values:
        # - Wonder-Ultra
        # - Wonder-Ultra-Flash
        # - Wonder-Pro
        # - Wonder-Standard
        # - Wonder-Select-Standard
        # - Wonder-Select-Prime
        # - kling-4.5-preview
        self.model = model
        # The number of outputs. Valid values: 1 to 4. Default value: 1.
        self.n = n
        # The output configuration JSON string. OssUri is the optional Object Storage Service (OSS) output directory of the customer. If this parameter is not specified, a signed URL for the service-generated artifact is returned.
        self.output = output
        # The resolution. Valid values:
        # - 1080P
        # - 720P (default)
        # - 480P
        # 
        # **Note:** kling-4.5-preview supports only 480P and 1080P. The default value is 1080P.
        self.resolution = resolution
        # The scene type. Valid values: general.
        self.scene = scene
        # The custom user parameters. A JSON string. The callback result returns this parameter as is. The system reserves the NotifyAddress field, which is the callback URL. A callback is triggered after the task is completed.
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

