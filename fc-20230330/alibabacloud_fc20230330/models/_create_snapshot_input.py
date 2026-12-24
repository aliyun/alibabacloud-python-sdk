# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSnapshotInput(DaraModel):
    def __init__(
        self,
        description: str = None,
        session_id: str = None,
    ):
        # The description of the snapshot. It cannot contain control characters and is limited to 256 UTF-8 bytes in length.
        self.description = description
        # The unique identifier of the function session.
        self.session_id = session_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.session_id is not None:
            result['sessionId'] = self.session_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('sessionId') is not None:
            self.session_id = m.get('sessionId')

        return self

