# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateTicketRequest(DaraModel):
    def __init__(
        self,
        category_id: str = None,
        description: str = None,
        severity: int = None,
    ):
        # This parameter is required.
        self.category_id = category_id
        # This parameter is required.
        self.description = description
        # This parameter is required.
        self.severity = severity

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['CategoryId'] = self.category_id

        if self.description is not None:
            result['Description'] = self.description

        if self.severity is not None:
            result['Severity'] = self.severity

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CategoryId') is not None:
            self.category_id = m.get('CategoryId')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Severity') is not None:
            self.severity = m.get('Severity')

        return self

