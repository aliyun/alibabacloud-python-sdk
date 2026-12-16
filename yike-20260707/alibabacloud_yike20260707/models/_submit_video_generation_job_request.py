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
        # The aspect ratio. Valid values: 16:9 (default), 9:16, 4:3, 3:4, 1:1, 21:9, and adaptive. For Wonder-Select-*, adaptive is available only for video_edit and video_extend.
        self.aspect_ratio = aspect_ratio
        # The idempotency parameter. A unique, case-sensitive, 32-character random string. This parameter ensures that the request is completed only once, preventing duplicate operations caused by multiple retries.
        self.client_token = client_token
        # The output duration. Valid values: 4 to 15 seconds. Default value: 5s.
        # - For the video_edit type, only -1 (adaptive) can be specified.
        # - For Wonder-Ultra-* models, the supported duration is 4 to 30 seconds.
        # - For Wonder-Select-* models, the supported duration is 2 to 45 seconds.
        self.duration = duration
        # The task input. Required. A JSON string that contains the following fields:
        # - Prompt: String. Required. The prompt. For the Wonder-Select series, this field is required only for text-to-video and is optional for other job types.
        # - Medias: The media list.
        #   - When JobType is set to image_to_video, this field is required and only one media file is needed.
        #   - When JobType is set to first_last_frame, this field is required and exactly two media files are needed.
        #   - When JobType is set to last_frame, this field is required and only one media file is needed.
        #   - When JobType is set to reference_to_video, this field is required. The maximum number of media files is 9 (up to 15 for Wonder-Pro and Wonder-Standard, up to 50 for Wonder-Ultra, up to 20 for Wonder-Ultra-Flash, and at least 1 for Wonder-Select-* with up to 50 images, 10 videos, and 10 audio files. The duration of a single video must be between 2 and 45 seconds).
        # > The Media structure contains the following fields: Type, the media type. String. Valid values: `image`, `video`, and `audio`. URL, the media download URL. String. MediaId, the media asset ID. String.
        # >
        self.input = input
        # The job feature parameters. A JSON string that contains the following fields:
        # - EnableAudio: Boolean. Optional. Specifies whether to output audio. Valid values: true (yes) and false (no).
        # - Watermark: Boolean. Optional. Specifies whether to include a watermark. Valid values: true (includes an "AI-generated" watermark in the bottom right corner of the video) and false (no watermark).
        # - OutputFormat: String. Optional. Valid values: mov and mp4. Valid only for Wonder-Ultra-* and Wonder-Select-*.
        # - ReturnLastFrame: Boolean. Optional. Specifies whether to return the last frame. Valid values: true (yes) and false (no). Valid only for the Wonder series.
        self.job_parameters = job_parameters
        # The job type. Required. Valid values:
        # - text_to_video: text-to-video
        # - image_to_video: image-to-video
        # - first_last_frame: first and last frame-to-video
        # - reference_to_video: reference-to-video
        # - video_extend: video extension (valid only for Wonder-Ultra-* and Wonder-Select-*)
        # - video_edit: video editing (valid only for Wonder-Ultra-* and Wonder-Select-*)
        # - last_frame: last frame-to-video (valid only for Wonder-Select-*)
        # - auto: all-purpose reference model (valid only for Wonder-Select-*)
        self.job_type = job_type
        # The media processing configuration. A JSON string that contains the following fields:
        # - EnableSubtitleRemoval: Boolean. Specifies whether to remove subtitles. Valid values: true (yes) and false (no, default).
        # - EnableAudioRemoval: Array. Specifies whether to remove unexpected audio effects. Valid values: empty or `[]` (no processing), `["bgm"]` (remove background music), and `["sfx"]` (remove sound effects).
        # - EnableVideoEnhanced: Boolean. Specifies whether to enable image enhancement. Valid values: true (yes) and false (no, default). Valid only for Wonder-Select-*.
        self.media_processing = media_processing
        # The model name. Required. Valid values:
        # - Wonder-Ultra
        # - Wonder-Ultra-Flash
        # - Wonder-Pro
        # - Wonder-Standard
        # - Wonder-Select-Standard
        # - Wonder-Select-Prime
        self.model = model
        # The number of outputs. Valid values: 1 to 4. Default value: 1.
        self.n = n
        # The output configuration JSON string. OssUri is the optional customer OSS output directory. If not specified, a signed URL for the service-generated artifact is returned.
        self.output = output
        # The resolution. Valid values:
        # - 1080P
        # - 720P (default)
        # - 480P
        self.resolution = resolution
        # The scene type. Enumerated type. Currently, only `general` is supported.
        self.scene = scene
        # The user-defined parameters. A JSON string that is returned as-is in the callback result. The system reserved field NotifyAddress specifies the callback URL. The system calls back this URL after the task is completed.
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

