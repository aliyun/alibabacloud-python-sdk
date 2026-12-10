# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RenderAlertMetricShrinkRequest(DaraModel):
    def __init__(
        self,
        filter_values_shrink: str = None,
        param_values_shrink: str = None,
    ):
        # The filter condition values.
        self.filter_values_shrink = filter_values_shrink
        # The actual values of the parameters. This parameter is required if user input is involved, such as INPUT_PARAM or SELECT_PARAM types. Read-only text parameters of the TEXT_PARAM type do not need to be provided.
        self.param_values_shrink = param_values_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.filter_values_shrink is not None:
            result['filterValues'] = self.filter_values_shrink

        if self.param_values_shrink is not None:
            result['paramValues'] = self.param_values_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('filterValues') is not None:
            self.filter_values_shrink = m.get('filterValues')

        if m.get('paramValues') is not None:
            self.param_values_shrink = m.get('paramValues')

        return self

