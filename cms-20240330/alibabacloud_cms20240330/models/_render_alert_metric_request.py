# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class RenderAlertMetricRequest(DaraModel):
    def __init__(
        self,
        filter_values: List[main_models.AlertRuleAlertMetricInputFilterValue] = None,
        param_values: List[main_models.AlertRuleAlertMetricInputParamValue] = None,
    ):
        # The filter condition values.
        self.filter_values = filter_values
        # The actual values of the parameters. This parameter is required if user input is involved, such as INPUT_PARAM or SELECT_PARAM types. Read-only text parameters of the TEXT_PARAM type do not need to be provided.
        self.param_values = param_values

    def validate(self):
        if self.filter_values:
            for v1 in self.filter_values:
                 if v1:
                    v1.validate()
        if self.param_values:
            for v1 in self.param_values:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['filterValues'] = []
        if self.filter_values is not None:
            for k1 in self.filter_values:
                result['filterValues'].append(k1.to_map() if k1 else None)

        result['paramValues'] = []
        if self.param_values is not None:
            for k1 in self.param_values:
                result['paramValues'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.filter_values = []
        if m.get('filterValues') is not None:
            for k1 in m.get('filterValues'):
                temp_model = main_models.AlertRuleAlertMetricInputFilterValue()
                self.filter_values.append(temp_model.from_map(k1))

        self.param_values = []
        if m.get('paramValues') is not None:
            for k1 in m.get('paramValues'):
                temp_model = main_models.AlertRuleAlertMetricInputParamValue()
                self.param_values.append(temp_model.from_map(k1))

        return self

