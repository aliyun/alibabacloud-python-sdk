# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TranspositionResult(DaraModel):
    def __init__(
        self,
        target_language: str = None,
        translated_text: str = None,
    ):
        # - The target language for translation transposition. For more information, see the list of target languages for video translation.
        # - This field is only used in video translation scenarios.
        self.target_language = target_language
        # - The text after translation transposition, which is the expected output text after the matched hot word is translated. The maximum length is 100 characters.
        # - This field is only used in scenarios related to the translation feature.
        self.translated_text = translated_text

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.target_language is not None:
            result['TargetLanguage'] = self.target_language

        if self.translated_text is not None:
            result['TranslatedText'] = self.translated_text

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('TargetLanguage') is not None:
            self.target_language = m.get('TargetLanguage')

        if m.get('TranslatedText') is not None:
            self.translated_text = m.get('TranslatedText')

        return self

