# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SubmitVideoCreativeGenerationJobRequest(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        avatar_data: str = None,
        job_params: str = None,
        output_languages: str = None,
        resolution: str = None,
        scene_type: str = None,
        user_data: str = None,
        user_materials: str = None,
        with_subtitles: bool = None,
    ):
        # The aspect ratio. Valid values: 16:9 (default), 9:16, 4:3, and 3:4.
        # 
        # This parameter is required.
        self.aspect_ratio = aspect_ratio
        # The digital human information. It is a JSON string and is required for the creator-talk, creator-sales, and avatar-broadcast scenes. It contains the following fields:
        # - AvatarPortrait: the digital human portrait. Required. String. The media asset ID of the portrait image or the image URL.
        # - AvatarVoice: the digital human voice. Optional. String. The audio ID of the human voice or the audio URL.
        self.avatar_data = avatar_data
        # The job parameters. It is a JSON string and contains the following fields:
        # - TextType: Integer. Required. The text type. Valid values: 1 (original draft, such as product or news information, which the system automatically converts into a voiceover script) and 2 (voiceover script).
        # - TextContent: String. Required. The text content. Maximum length: 10,000 characters.
        # - VoiceDuration: Integer. Optional. The expected voiceover duration. Set this field when TextType is 1. Unit: seconds. Default value: 60. The final video will be slightly shorter than the expected duration.
        # - NarrationVoiceId: String. The narration voice ID. Only valid for briefing-voiceover.
        # - SceneImage: Object. Optional. The scene image. Only the three creator marketing scenes (creator-sales, creator-talk, and product-showcase) can carry effective fields. If effective fields are passed in other scenes, an InvalidParameter error is returned. If both fields are empty (including not passed or an empty object {}), it is equivalent to not being provided, and the behavior is consistent with the existing pipeline without rejecting the job. Prompt and BackgroundMediaId or BackgroundMediaUrl are both optional, can coexist, and are not mutually exclusive. If only Prompt is passed, the text mode is used to generate a scene image. If only the background image is passed, the background image mode is used to fuse based on the background image. If both are passed, the background image prevails. If both BackgroundMediaId and BackgroundMediaUrl are passed, BackgroundMediaUrl takes precedence. It contains the following sub-fields:
        #   - Prompt: String. Optional. The text description of the scene image. Maximum length: 2,000 characters. If the length exceeds the limit, an InvalidParameter error is returned. A blank string is considered as not provided.
        #   - BackgroundMediaId: String. Optional. The media asset ID of the background image. It is parsed into a URL by ice-media during submission. If the parsing fails, the job is rejected immediately.
        #   - BackgroundMediaUrl: String. Optional. The direct URL of the background image. It must be an HTTP or HTTPS URL. In this case, media asset parsing is not performed.
        # - Watermark: Boolean. Optional. Specifies whether to enable the AI watermark. Valid values: true and false.
        # - SubtitleLayout: String. Optional. The subtitle layout strategy. Valid values: single-line (single line first) and auto-wrap (automatic line wrapping). Default value: auto-wrap. This field takes effect only when WithSubtitles is set to true.
        # 
        # This parameter is required.
        self.job_params = job_params
        # The output language. It is a JSON array string. Valid values: CN, EN, and YUE. avatar-broadcast and creator-sales only support Chinese.
        self.output_languages = output_languages
        # The resolution. Valid values:
        # - 1080P
        # - 720P (default)
        # 
        # This parameter is required.
        self.resolution = resolution
        # The scene type. Valid values:
        # - briefing-voiceover: News broadcast (supplements voiceover with B-roll footage or without a digital human).
        # - creator-talk: Creator explanation (multi-shot, news, science, or finance).
        # - creator-sales: Creator sales (three-part structure, sales, review, or store visit).
        # - avatar-broadcast: Digital human broadcast (fixed single shot, broadcast, announcement, or template).
        # 
        # This parameter is required.
        self.scene_type = scene_type
        # The custom parameters. It is a JSON string and is returned as-is in query or callback results. Maximum length: 8,192 characters. System reserved words:
        # * NotifyAddress: the callback URL (must start with http(s)://, maximum length: 2,048 characters). The callback is triggered after the node reaches the desired state.
        # * UserId: the UID of the actual resource ownership. If missing, it falls back to CallerUid.
        self.user_data = user_data
        # The list of user materials. It is a JSON array string and contains the following fields:
        # - MediaId: the media asset ID (images or videos uploaded to Wanjing Yike).
        # - Type: the media type.
        # - Action: the material usage method. Valid values: match (matches suitable clips from the video material based on the voiceover) and insert (inserts the video material before the CTA shot, which is intelligently analyzed after generating shots based on the voiceover, and is only valid for videos). Default value: match.
        self.user_materials = user_materials
        # Specifies whether to include subtitles. Default value: true.
        self.with_subtitles = with_subtitles

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aspect_ratio is not None:
            result['AspectRatio'] = self.aspect_ratio

        if self.avatar_data is not None:
            result['AvatarData'] = self.avatar_data

        if self.job_params is not None:
            result['JobParams'] = self.job_params

        if self.output_languages is not None:
            result['OutputLanguages'] = self.output_languages

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.scene_type is not None:
            result['SceneType'] = self.scene_type

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.user_materials is not None:
            result['UserMaterials'] = self.user_materials

        if self.with_subtitles is not None:
            result['WithSubtitles'] = self.with_subtitles

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AspectRatio') is not None:
            self.aspect_ratio = m.get('AspectRatio')

        if m.get('AvatarData') is not None:
            self.avatar_data = m.get('AvatarData')

        if m.get('JobParams') is not None:
            self.job_params = m.get('JobParams')

        if m.get('OutputLanguages') is not None:
            self.output_languages = m.get('OutputLanguages')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('SceneType') is not None:
            self.scene_type = m.get('SceneType')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('UserMaterials') is not None:
            self.user_materials = m.get('UserMaterials')

        if m.get('WithSubtitles') is not None:
            self.with_subtitles = m.get('WithSubtitles')

        return self

