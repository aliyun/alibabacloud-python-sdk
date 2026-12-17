# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class UpdateAccountLabelRequest(DaraModel):
    def __init__(
        self,
        label_series: str = None,
        label_types: List[str] = None,
        operation: str = None,
    ):
        # The label series, which serves as the label key. Known valid values:
        # - **SasTest**: The label series for users in the public preview of attack surface management.
        # - **CaasmTask**: The label series for users who have run CAASM tasks.
        # The set of valid values is managed by dynamic configurations. The actual values are subject to the server.
        # 
        # This parameter is required.
        self.label_series = label_series
        # The list of label values. This parameter is used together with LabelSeries. You can specify up to 100 label values.
        # 
        # This parameter is required.
        self.label_types = label_types
        # The operation type. Valid values:
        # - **create**: Creates a label.
        # - **delete**: Deletes a label.
        # The values are case-insensitive. If you specify other values, an invalid parameter error is returned.
        # 
        # This parameter is required.
        self.operation = operation

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.label_series is not None:
            result['LabelSeries'] = self.label_series

        if self.label_types is not None:
            result['LabelTypes'] = self.label_types

        if self.operation is not None:
            result['Operation'] = self.operation

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('LabelSeries') is not None:
            self.label_series = m.get('LabelSeries')

        if m.get('LabelTypes') is not None:
            self.label_types = m.get('LabelTypes')

        if m.get('Operation') is not None:
            self.operation = m.get('Operation')

        return self

