# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateWorkgroupResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        workgroup_id: str = None,
    ):
        # The request ID.
        self.request_id = request_id
        # The workgroup ID.
        self.workgroup_id = workgroup_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.workgroup_id is not None:
            result['WorkgroupId'] = self.workgroup_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('WorkgroupId') is not None:
            self.workgroup_id = m.get('WorkgroupId')

        return self

