# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateVendorResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        vendor_id: str = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The ID of the vendor.
        self.vendor_id = vendor_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.vendor_id is not None:
            result['VendorId'] = self.vendor_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('VendorId') is not None:
            self.vendor_id = m.get('VendorId')

        return self

