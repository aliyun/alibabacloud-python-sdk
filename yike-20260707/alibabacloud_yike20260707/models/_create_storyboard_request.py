# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateStoryboardRequest(DaraModel):
    def __init__(
        self,
        aspect_ratio: str = None,
        custom_params: str = None,
        language: str = None,
        name: str = None,
        resolution: str = None,
        script_type: str = None,
        script_url: str = None,
        storyboard_type: str = None,
        style: str = None,
        user_data: str = None,
        video_model: str = None,
    ):
        # The aspect ratio. Valid values: 16:9, 9:16, 4:3, and 3:4. Other values are rejected. Default value: 9:16.
        self.aspect_ratio = aspect_ratio
        # The optional configuration parameters used when running a custom action.
        self.custom_params = custom_params
        # The language. Default value: zh.
        # Supported languages: ar, de, en, es, fr, hi, id, ja, ko, ms, pt, ru, th, vi, yue, zh, and zh-tw.
        # 
        # - ar: Arabic
        # - de: German
        # - en: English
        # - es: Spanish
        # - fr: French
        # - hi: Hindi
        # - id: Indonesian
        # - ja: Japanese
        # - ko: Korean
        # - ms: Malay
        # - pt: Portuguese
        # - ru: Russian
        # - th: Thai
        # - vi: Vietnamese
        # - yue: Cantonese
        # - zh: Chinese
        # - zh-tw: Traditional Chinese
        self.language = language
        # The name of the storyboard. The name can be up to 64 characters in length. This parameter is optional and used only for display purposes.
        self.name = name
        # The resolution. Valid values: 720P and 1080P. Default value: 1080P.
        self.resolution = resolution
        # The scenario type. This is a scenario semantic declaration at the same level as StoryboardType, which determines the engine type used for delivering shot natural language semantics. This parameter is required when StoryboardType is set to marketing. Valid values: briefing-voiceover (news voiceover broadcasting) and creator-sales-oneshot (influencer sales one-shot). For other StoryboardType values, the default value is the StoryboardType itself. If explicitly specified, the value must match the StoryboardType. Otherwise, the request is rejected.
        self.script_type = script_type
        # The URL used to download the script content.
        self.script_url = script_url
        # The storyboard type. Valid values: marketing (marketing scenarios), shortDrama (short drama scenarios), and general (general scenarios).
        # 
        # This parameter is required.
        self.storyboard_type = storyboard_type
        # The description of the visual style. The description can be up to 512 characters in length.
        self.style = style
        # The custom parameters. The value must be a JSON-formatted string.
        self.user_data = user_data
        # The video model.
        self.video_model = video_model

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.aspect_ratio is not None:
            result['AspectRatio'] = self.aspect_ratio

        if self.custom_params is not None:
            result['CustomParams'] = self.custom_params

        if self.language is not None:
            result['Language'] = self.language

        if self.name is not None:
            result['Name'] = self.name

        if self.resolution is not None:
            result['Resolution'] = self.resolution

        if self.script_type is not None:
            result['ScriptType'] = self.script_type

        if self.script_url is not None:
            result['ScriptUrl'] = self.script_url

        if self.storyboard_type is not None:
            result['StoryboardType'] = self.storyboard_type

        if self.style is not None:
            result['Style'] = self.style

        if self.user_data is not None:
            result['UserData'] = self.user_data

        if self.video_model is not None:
            result['VideoModel'] = self.video_model

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AspectRatio') is not None:
            self.aspect_ratio = m.get('AspectRatio')

        if m.get('CustomParams') is not None:
            self.custom_params = m.get('CustomParams')

        if m.get('Language') is not None:
            self.language = m.get('Language')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Resolution') is not None:
            self.resolution = m.get('Resolution')

        if m.get('ScriptType') is not None:
            self.script_type = m.get('ScriptType')

        if m.get('ScriptUrl') is not None:
            self.script_url = m.get('ScriptUrl')

        if m.get('StoryboardType') is not None:
            self.storyboard_type = m.get('StoryboardType')

        if m.get('Style') is not None:
            self.style = m.get('Style')

        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        if m.get('VideoModel') is not None:
            self.video_model = m.get('VideoModel')

        return self

