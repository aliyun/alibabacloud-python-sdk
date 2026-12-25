# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VideoTranslationShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_code: str = None,
        capabilities_shrink: str = None,
        enable_lip_sync: bool = None,
        enable_quality_check: bool = None,
        enhance_speech_clarity: bool = None,
        erase_only: bool = None,
        remove_logo: bool = None,
        source_language: str = None,
        subtitle_mode: str = None,
        target_language: str = None,
        video_url: str = None,
    ):
        # The font business code.
        self.biz_code = biz_code
        # The list of translation capabilities. Valid values: speech and visual. You can select both. At least one capability must be specified. Duplicate values are not accepted.
        # 
        # This parameter is required.
        self.capabilities_shrink = capabilities_shrink
        # Specifies whether to enable lip sync. Default value: false.
        self.enable_lip_sync = enable_lip_sync
        # Specifies whether to enable the quality check for on-screen text processing. This parameter takes effect only when the Capabilities parameter includes visual and is explicitly set to true. If only speech is selected, this parameter is ignored. The system does not perform quality checks, return quality check fields, or report errors due to this parameter. Enabling the quality check may increase the waiting time. Do not enable it unless necessary. Default value: false.
        self.enable_quality_check = enable_quality_check
        # Specifies whether to enable speech clarity enhancement. Default value: false. This parameter takes effect only when Capabilities includes speech.
        self.enhance_speech_clarity = enhance_speech_clarity
        # Specifies whether to only erase on-screen text without translation. This parameter is valid only when the Capabilities parameter includes visual. Valid values:
        # - true: Erases only the on-screen text without translation.
        # - false: Translates the on-screen text.
        # Default value: false.
        self.erase_only = erase_only
        # Specifies whether to erase brand logos. This parameter is valid only when the Capabilities parameter includes visual. Valid values:
        # - true: Erases brand logos.
        # - false: Retains brand logos.
        # Default value: false. This parameter is independent of the EraseOnly parameter.
        self.remove_logo = remove_logo
        # The language of the original video (source language). For supported languages, see Language support.
        self.source_language = source_language
        # Specifies the subtitle processing mode. This parameter is valid only when the Capabilities parameter includes speech. Valid values:
        # - erase: Erases only the original subtitles.
        # - replace: Replaces the original subtitles with translated subtitles. The original subtitles are erased and subtitles synchronized with the translated speech are added.
        # - If this parameter is not specified, the original subtitles are not processed. The original subtitles are not erased and no new subtitles are added.
        self.subtitle_mode = subtitle_mode
        # Required when the Capabilities parameter includes speech. If only visual is included and EraseOnly is set to true, this parameter is optional and is ignored if provided. Required in all other cases.
        self.target_language = target_language
        # The URL of the video (MP4/MOV, ≤ 200 MB).
        # 
        # This parameter is required.
        self.video_url = video_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_code is not None:
            result['BizCode'] = self.biz_code

        if self.capabilities_shrink is not None:
            result['Capabilities'] = self.capabilities_shrink

        if self.enable_lip_sync is not None:
            result['EnableLipSync'] = self.enable_lip_sync

        if self.enable_quality_check is not None:
            result['EnableQualityCheck'] = self.enable_quality_check

        if self.enhance_speech_clarity is not None:
            result['EnhanceSpeechClarity'] = self.enhance_speech_clarity

        if self.erase_only is not None:
            result['EraseOnly'] = self.erase_only

        if self.remove_logo is not None:
            result['RemoveLogo'] = self.remove_logo

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.subtitle_mode is not None:
            result['SubtitleMode'] = self.subtitle_mode

        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        if self.video_url is not None:
            result['VideoUrl'] = self.video_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizCode') is not None:
            self.biz_code = m.get('BizCode')

        if m.get('Capabilities') is not None:
            self.capabilities_shrink = m.get('Capabilities')

        if m.get('EnableLipSync') is not None:
            self.enable_lip_sync = m.get('EnableLipSync')

        if m.get('EnableQualityCheck') is not None:
            self.enable_quality_check = m.get('EnableQualityCheck')

        if m.get('EnhanceSpeechClarity') is not None:
            self.enhance_speech_clarity = m.get('EnhanceSpeechClarity')

        if m.get('EraseOnly') is not None:
            self.erase_only = m.get('EraseOnly')

        if m.get('RemoveLogo') is not None:
            self.remove_logo = m.get('RemoveLogo')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('SubtitleMode') is not None:
            self.subtitle_mode = m.get('SubtitleMode')

        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        if m.get('VideoUrl') is not None:
            self.video_url = m.get('VideoUrl')

        return self

