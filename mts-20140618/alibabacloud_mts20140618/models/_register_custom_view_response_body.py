# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RegisterCustomViewResponseBody(DaraModel):
    def __init__(
        self,
        custom_view_id: str = None,
        request_id: str = None,
    ):
        # The ID of the view image for the custom entity.
        self.custom_view_id = custom_view_id
        # The unique ID of the request.
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_view_id is not None:
            result['CustomViewId'] = self.custom_view_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomViewId') is not None:
            self.custom_view_id = m.get('CustomViewId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

