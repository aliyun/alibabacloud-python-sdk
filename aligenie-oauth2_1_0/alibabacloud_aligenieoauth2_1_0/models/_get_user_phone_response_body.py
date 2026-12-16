# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetUserPhoneResponseBody(DaraModel):
    def __init__(
        self,
        phone: str = None,
        request_id: str = None,
    ):
        # Phone number attached to the Tmall Genie user
        self.phone = phone
        # Id of the request
        self.request_id = request_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.phone is not None:
            result['Phone'] = self.phone

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Phone') is not None:
            self.phone = m.get('Phone')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

