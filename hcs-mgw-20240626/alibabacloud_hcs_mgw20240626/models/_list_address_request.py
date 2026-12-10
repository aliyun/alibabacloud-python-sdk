# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListAddressRequest(DaraModel):
    def __init__(
        self,
        count: int = None,
        marker: str = None,
    ):
        # Specifies the number of migration addresses to return.  
        # Valid values: greater than 0 and less than or equal to 1000.  
        # Default value: 1000.
        self.count = count
        # Specifies the marker after which migration addresses are listed.  
        # Default value: none.
        self.marker = marker

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['count'] = self.count

        if self.marker is not None:
            result['marker'] = self.marker

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('count') is not None:
            self.count = m.get('count')

        if m.get('marker') is not None:
            self.marker = m.get('marker')

        return self

