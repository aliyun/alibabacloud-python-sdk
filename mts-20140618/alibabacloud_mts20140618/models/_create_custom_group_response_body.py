# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateCustomGroupResponseBody(DaraModel):
    def __init__(
        self,
        custom_group_id: str = None,
        request_id: str = None,
    ):
        # The ID of the custom library. Save this ID for use in subsequent API calls.
        self.custom_group_id = custom_group_id
        # The unique request ID.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_group_id is not None:
            result['CustomGroupId'] = self.custom_group_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomGroupId') is not None:
            self.custom_group_id = m.get('CustomGroupId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

