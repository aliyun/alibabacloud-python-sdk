# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetObservabilityConfigResponseBody(DaraModel):
    def __init__(
        self,
        observability_tag: str = None,
        request_id: str = None,
        status: str = None,
    ):
        self.observability_tag = observability_tag
        self.request_id = request_id
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.observability_tag is not None:
            result['ObservabilityTag'] = self.observability_tag

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ObservabilityTag') is not None:
            self.observability_tag = m.get('ObservabilityTag')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

