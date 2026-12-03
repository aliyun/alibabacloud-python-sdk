# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_bailian20231229 import models as main_models
from darabonba.model import DaraModel

class GetAlipayUrlResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAlipayUrlResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
        self.data = data
        # The unique ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            temp_model = main_models.GetAlipayUrlResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetAlipayUrlResponseBodyData(DaraModel):
    def __init__(
        self,
        code: str = None,
        qr_url: str = None,
    ):
        # The tipping code used to query the tipping status.
        self.code = code
        # The generated tipping link.
        self.qr_url = qr_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.qr_url is not None:
            result['qrUrl'] = self.qr_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('qrUrl') is not None:
            self.qr_url = m.get('qrUrl')

        return self

