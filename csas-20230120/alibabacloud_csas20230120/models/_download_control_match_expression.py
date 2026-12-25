# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_csas20230120 import models as main_models
from darabonba.model import DaraModel

class DownloadControlMatchExpression(DaraModel):
    def __init__(
        self,
        conditions: List[main_models.DownloadControlMatchExpressionCondition] = None,
        formula: str = None,
    ):
        self.conditions = conditions
        self.formula = formula

    def validate(self):
        if self.conditions:
            for v1 in self.conditions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Conditions'] = []
        if self.conditions is not None:
            for k1 in self.conditions:
                result['Conditions'].append(k1.to_map() if k1 else None)

        if self.formula is not None:
            result['Formula'] = self.formula

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.conditions = []
        if m.get('Conditions') is not None:
            for k1 in m.get('Conditions'):
                temp_model = main_models.DownloadControlMatchExpressionCondition()
                self.conditions.append(temp_model.from_map(k1))

        if m.get('Formula') is not None:
            self.formula = m.get('Formula')

        return self

