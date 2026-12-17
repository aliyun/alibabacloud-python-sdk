# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteOptimizationProjectRequest(DaraModel):
    def __init__(
        self,
        retain_data: bool = None,
    ):
        # Specifies whether to retain the self-managed exclusive datasets and data of the project.
        self.retain_data = retain_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.retain_data is not None:
            result['retainData'] = self.retain_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('retainData') is not None:
            self.retain_data = m.get('retainData')

        return self

