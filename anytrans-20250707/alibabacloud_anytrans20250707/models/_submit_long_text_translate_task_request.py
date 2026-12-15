# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Any

from alibabacloud_anytrans20250707 import models as main_models
from darabonba.model import DaraModel

class SubmitLongTextTranslateTaskRequest(DaraModel):
    def __init__(
        self,
        ext: main_models.SubmitLongTextTranslateTaskRequestExt = None,
        format: str = None,
        scene: str = None,
        source_language: str = None,
        target_language: str = None,
        text: str = None,
        workspace_id: str = None,
    ):
        # The extended parameters that control the translation feature.
        self.ext = ext
        # The translation format.
        self.format = format
        # The translation model.
        self.scene = scene
        # The source language.
        self.source_language = source_language
        # The target language.
        self.target_language = target_language
        # The long text to be translated.
        self.text = text
        # The ID of the Model Studio workspace used for the current request.
        # 
        # This parameter is required.
        self.workspace_id = workspace_id

    def validate(self):
        if self.ext:
            self.ext.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ext is not None:
            result['ext'] = self.ext.to_map()

        if self.format is not None:
            result['format'] = self.format

        if self.scene is not None:
            result['scene'] = self.scene

        if self.source_language is not None:
            result['sourceLanguage'] = self.source_language

        if self.target_language is not None:
            result['targetLanguage'] = self.target_language

        if self.text is not None:
            result['text'] = self.text

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ext') is not None:
            temp_model = main_models.SubmitLongTextTranslateTaskRequestExt()
            self.ext = temp_model.from_map(m.get('ext'))

        if m.get('format') is not None:
            self.format = m.get('format')

        if m.get('scene') is not None:
            self.scene = m.get('scene')

        if m.get('sourceLanguage') is not None:
            self.source_language = m.get('sourceLanguage')

        if m.get('targetLanguage') is not None:
            self.target_language = m.get('targetLanguage')

        if m.get('text') is not None:
            self.text = m.get('text')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class SubmitLongTextTranslateTaskRequestExt(DaraModel):
    def __init__(
        self,
        config: main_models.SubmitLongTextTranslateTaskRequestExtConfig = None,
        domain_hint: str = None,
        examples: List[main_models.SubmitLongTextTranslateTaskRequestExtExamples] = None,
        param_map: Any = None,
        sensitives: List[str] = None,
        terminologies: List[main_models.SubmitLongTextTranslateTaskRequestExtTerminologies] = None,
        text_transform: main_models.SubmitLongTextTranslateTaskRequestExtTextTransform = None,
        tracking_data: str = None,
    ):
        # The translation behavior control.
        self.config = config
        # The domain hint. This is a natural language text in English used to indicate the translation style of the large language model.
        self.domain_hint = domain_hint
        # The list of translation examples.
        self.examples = examples
        # The extension parameter settings. bizUserId: the user ID at the business level, used to distinguish different business users and achieve user-isolated glossary intervention without mutual interference. bizType: the business scenario type or identity, used to distinguish different scenarios and achieve scenario-isolated glossary intervention without mutual interference.
        self.param_map = param_map
        # The sensitive word dictionary.
        self.sensitives = sensitives
        # The translation terminology dictionary.
        self.terminologies = terminologies
        # The case conversion for the translated text.
        self.text_transform = text_transform
        # The user-defined pass-through data. The translation service does not process this data and returns it as is for scenarios such as instrumentation.
        self.tracking_data = tracking_data

    def validate(self):
        if self.config:
            self.config.validate()
        if self.examples:
            for v1 in self.examples:
                 if v1:
                    v1.validate()
        if self.terminologies:
            for v1 in self.terminologies:
                 if v1:
                    v1.validate()
        if self.text_transform:
            self.text_transform.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['config'] = self.config.to_map()

        if self.domain_hint is not None:
            result['domainHint'] = self.domain_hint

        result['examples'] = []
        if self.examples is not None:
            for k1 in self.examples:
                result['examples'].append(k1.to_map() if k1 else None)

        if self.param_map is not None:
            result['paramMap'] = self.param_map

        if self.sensitives is not None:
            result['sensitives'] = self.sensitives

        result['terminologies'] = []
        if self.terminologies is not None:
            for k1 in self.terminologies:
                result['terminologies'].append(k1.to_map() if k1 else None)

        if self.text_transform is not None:
            result['textTransform'] = self.text_transform.to_map()

        if self.tracking_data is not None:
            result['trackingData'] = self.tracking_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('config') is not None:
            temp_model = main_models.SubmitLongTextTranslateTaskRequestExtConfig()
            self.config = temp_model.from_map(m.get('config'))

        if m.get('domainHint') is not None:
            self.domain_hint = m.get('domainHint')

        self.examples = []
        if m.get('examples') is not None:
            for k1 in m.get('examples'):
                temp_model = main_models.SubmitLongTextTranslateTaskRequestExtExamples()
                self.examples.append(temp_model.from_map(k1))

        if m.get('paramMap') is not None:
            self.param_map = m.get('paramMap')

        if m.get('sensitives') is not None:
            self.sensitives = m.get('sensitives')

        self.terminologies = []
        if m.get('terminologies') is not None:
            for k1 in m.get('terminologies'):
                temp_model = main_models.SubmitLongTextTranslateTaskRequestExtTerminologies()
                self.terminologies.append(temp_model.from_map(k1))

        if m.get('textTransform') is not None:
            temp_model = main_models.SubmitLongTextTranslateTaskRequestExtTextTransform()
            self.text_transform = temp_model.from_map(m.get('textTransform'))

        if m.get('trackingData') is not None:
            self.tracking_data = m.get('trackingData')

        return self

class SubmitLongTextTranslateTaskRequestExtTextTransform(DaraModel):
    def __init__(
        self,
        to_lower: bool = None,
        to_title: bool = None,
        to_upper: bool = None,
    ):
        # Specifies whether to convert all translated text to lowercase.
        self.to_lower = to_lower
        # Specifies whether to capitalize the first letter of each word in the translated text.
        self.to_title = to_title
        # Specifies whether to convert all translated text to uppercase.
        self.to_upper = to_upper

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.to_lower is not None:
            result['toLower'] = self.to_lower

        if self.to_title is not None:
            result['toTitle'] = self.to_title

        if self.to_upper is not None:
            result['toUpper'] = self.to_upper

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('toLower') is not None:
            self.to_lower = m.get('toLower')

        if m.get('toTitle') is not None:
            self.to_title = m.get('toTitle')

        if m.get('toUpper') is not None:
            self.to_upper = m.get('toUpper')

        return self

class SubmitLongTextTranslateTaskRequestExtTerminologies(DaraModel):
    def __init__(
        self,
        src: str = None,
        tgt: str = None,
    ):
        # The source text.
        self.src = src
        # The translated text after intervention.
        self.tgt = tgt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.src is not None:
            result['src'] = self.src

        if self.tgt is not None:
            result['tgt'] = self.tgt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('src') is not None:
            self.src = m.get('src')

        if m.get('tgt') is not None:
            self.tgt = m.get('tgt')

        return self

class SubmitLongTextTranslateTaskRequestExtExamples(DaraModel):
    def __init__(
        self,
        src: str = None,
        tgt: str = None,
    ):
        # The source text.
        self.src = src
        # The target text.
        self.tgt = tgt

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.src is not None:
            result['src'] = self.src

        if self.tgt is not None:
            result['tgt'] = self.tgt

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('src') is not None:
            self.src = m.get('src')

        if m.get('tgt') is not None:
            self.tgt = m.get('tgt')

        return self

class SubmitLongTextTranslateTaskRequestExtConfig(DaraModel):
    def __init__(
        self,
        skip_csi_check: bool = None,
    ):
        # Specifies whether to skip the content moderation check. To skip the check, you must complete the process of disabling content moderation before calling this operation.
        self.skip_csi_check = skip_csi_check

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.skip_csi_check is not None:
            result['skipCsiCheck'] = self.skip_csi_check

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('skipCsiCheck') is not None:
            self.skip_csi_check = m.get('skipCsiCheck')

        return self

