# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class VisitDetailRequest(DaraModel):
    def __init__(
        self,
        visit_id: int = None,
    ):
        # The visit ID.
        self.visit_id = visit_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.visit_id is not None:
            result['VisitId'] = self.visit_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('VisitId') is not None:
            self.visit_id = m.get('VisitId')

        return self

