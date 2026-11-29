# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAuditConversionSourceResponseBody(DaraModel):
    def __init__(
        self,
        id: str = None,
        selected: bool = None,
    ):
        # The normalized ID of the transformation object.
        # 
        # This parameter is required.
        self.id = id
        # Indicates whether the object is selected for the transformation list of the current type. Valid values:
        # - true: The object is selected.
        # - false: The object is not selected. This value is also returned when no audit configuration exists. It does not indicate whether the object is online or the task is healthy.
        # 
        # This parameter is required.
        self.selected = selected

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.selected is not None:
            result['selected'] = self.selected

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('selected') is not None:
            self.selected = m.get('selected')

        return self

