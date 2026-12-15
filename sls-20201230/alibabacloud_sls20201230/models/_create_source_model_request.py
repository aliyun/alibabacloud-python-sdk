# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class CreateSourceModelRequest(DaraModel):
    def __init__(
        self,
        language: str = None,
        logstores: List[str] = None,
    ):
        # The language used to generate the model. Valid values: zh_cn (Simplified Chinese) and en_us (English). Default value: zh_cn. This setting is not saved. If you do not specify this parameter when regenerating the model, the value falls back to zh_cn.
        self.language = language
        # The list of Logstore names involved in the modeling task. If you omit this parameter or pass an empty array, all Logstores in the project are used for modeling.
        self.logstores = logstores

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.language is not None:
            result['language'] = self.language

        if self.logstores is not None:
            result['logstores'] = self.logstores

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('language') is not None:
            self.language = m.get('language')

        if m.get('logstores') is not None:
            self.logstores = m.get('logstores')

        return self

