# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class RegenerateSourceModelRequest(DaraModel):
    def __init__(
        self,
        language: str = None,
        logstores: List[str] = None,
    ):
        # The generation language. Valid values: zh_cn and en_us. Default value: zh_cn. This value is not inherited from the creation request and must be specified for each regeneration.
        self.language = language
        # The list of Logstore names used for modeling. If this parameter is omitted or an empty array is specified, all Logstores in the project are used for modeling.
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

