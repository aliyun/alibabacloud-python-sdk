# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateAppTranslateConfigShrinkRequest(DaraModel):
    def __init__(
        self,
        biz_id: str = None,
        display_mode: str = None,
        enabled: bool = None,
        skip_bot_translate: bool = None,
        source_language: str = None,
        target_languages_shrink: str = None,
        target_selector: str = None,
    ):
        # The business ID.
        # 
        # This parameter is required.
        self.biz_id = biz_id
        # The display mode of the frontend switcher. Valid values: floating (default), selector, and preset.
        self.display_mode = display_mode
        # Specifies whether the translation feature is enabled.
        # 
        # This parameter is required.
        self.enabled = enabled
        # Specifies whether to skip real-time translation when a crawler user agent is detected. Default value: false.
        self.skip_bot_translate = skip_bot_translate
        # The standard code of the website source language, such as zh-CN. This parameter is required when translation is enabled.
        self.source_language = source_language
        # The list of standard codes for enabled target languages. This parameter is required when translation is enabled and must contain at least one item.
        self.target_languages_shrink = target_languages_shrink
        # The target DOM CSS selector when displayMode is set to selector.
        self.target_selector = target_selector

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_id is not None:
            result['BizId'] = self.biz_id

        if self.display_mode is not None:
            result['DisplayMode'] = self.display_mode

        if self.enabled is not None:
            result['Enabled'] = self.enabled

        if self.skip_bot_translate is not None:
            result['SkipBotTranslate'] = self.skip_bot_translate

        if self.source_language is not None:
            result['SourceLanguage'] = self.source_language

        if self.target_languages_shrink is not None:
            result['TargetLanguages'] = self.target_languages_shrink

        if self.target_selector is not None:
            result['TargetSelector'] = self.target_selector

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BizId') is not None:
            self.biz_id = m.get('BizId')

        if m.get('DisplayMode') is not None:
            self.display_mode = m.get('DisplayMode')

        if m.get('Enabled') is not None:
            self.enabled = m.get('Enabled')

        if m.get('SkipBotTranslate') is not None:
            self.skip_bot_translate = m.get('SkipBotTranslate')

        if m.get('SourceLanguage') is not None:
            self.source_language = m.get('SourceLanguage')

        if m.get('TargetLanguages') is not None:
            self.target_languages_shrink = m.get('TargetLanguages')

        if m.get('TargetSelector') is not None:
            self.target_selector = m.get('TargetSelector')

        return self

