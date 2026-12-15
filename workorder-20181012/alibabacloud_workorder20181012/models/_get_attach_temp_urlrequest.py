# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel



class GetAttachTempURLRequest(DaraModel):
    def __init__(
        self,
        attach_id: str = None,
    ):
        # This parameter is required.
        self.attach_id = attach_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.attach_id is not None:
            result['AttachId'] = self.attach_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AttachId') is not None:
            self.attach_id = m.get('AttachId')

        return self

