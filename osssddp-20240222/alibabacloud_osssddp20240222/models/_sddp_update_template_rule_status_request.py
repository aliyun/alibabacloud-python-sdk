# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SddpUpdateTemplateRuleStatusRequest(DaraModel):
    def __init__(
        self,
        id: int = None,
        lang: str = None,
        llm_status: int = None,
        status: int = None,
    ):
        # The ID of the recognition model. You can obtain the ID by calling SddpGetTemplate.
        # 
        # This parameter is required.
        self.id = id
        # The language of the localizable text in the response. Common values are zh_cn (Simplified Chinese) and en_us (English).
        self.lang = lang
        # The AI recognition switch. A value of `1` indicates that AI recognition is enabled for the model, and a value of `0` indicates that AI recognition is disabled. The model switch is managed separately by Status. If you only want to modify the model switch, you can omit this parameter to retain the existing setting.
        self.llm_status = llm_status
        # The model switch. A value of `1` indicates that the model is enabled for recognition, and a value of `0` indicates that the model is disabled. This parameter can be used to adjust the data categories covered by the fixed recognition template for OSS. If you only want to modify the AI recognition switch, you can omit this parameter to retain the existing setting.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['Id'] = self.id

        if self.lang is not None:
            result['Lang'] = self.lang

        if self.llm_status is not None:
            result['LlmStatus'] = self.llm_status

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Lang') is not None:
            self.lang = m.get('Lang')

        if m.get('LlmStatus') is not None:
            self.llm_status = m.get('LlmStatus')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

