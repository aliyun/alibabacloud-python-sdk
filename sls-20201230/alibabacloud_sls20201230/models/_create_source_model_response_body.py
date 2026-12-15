# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSourceModelResponseBody(DaraModel):
    def __init__(
        self,
        status: str = None,
    ):
        # The status of the call result. If the request is accepted, the value is fixed to success. Modeling is an asynchronous process. A return value of success only indicates that the task has been submitted. To check whether the model is ready, call GetSourceModelStatus.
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

