# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDiagnoseReportRequest(DaraModel):
    def __init__(
        self,
        lang: str = None,
    ):
        # The language in which the intelligent diagnostic report is generated. Default value: the browser language. Valid values:
        # 
        # - en: English
        # - zh: Simplified Chinese
        # - zt: Traditional Chinese
        # - es: Spanish
        # - fr: French
        self.lang = lang

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.lang is not None:
            result['lang'] = self.lang

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('lang') is not None:
            self.lang = m.get('lang')

        return self

