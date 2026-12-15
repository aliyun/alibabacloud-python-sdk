# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from darabonba.model import DaraModel

class UpsertContextModelRequest(DaraModel):
    def __init__(
        self,
        elements: List[Dict[str, Any]] = None,
    ):
        # The list of elements to be created or updated. Elements with the exact same type, domain, and name are replaced entirely rather than merged field by field. This operation only writes elements and does not delete any existing elements.
        self.elements = elements

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.elements is not None:
            result['elements'] = self.elements

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('elements') is not None:
            self.elements = m.get('elements')

        return self

