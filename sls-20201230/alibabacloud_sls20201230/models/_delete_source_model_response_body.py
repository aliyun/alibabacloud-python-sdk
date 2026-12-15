# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteSourceModelResponseBody(DaraModel):
    def __init__(
        self,
        status: str = None,
    ):
        # The status of the call result. If the deletion is successful, success is returned. After the model is deleted, the model data of the project is no longer available, but you can recreate it. If no model has been created for the project, this operation returns 404.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('status') is not None:
            self.status = m.get('status')

        return self

