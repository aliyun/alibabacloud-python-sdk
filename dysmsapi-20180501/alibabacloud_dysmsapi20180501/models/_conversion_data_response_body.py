# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ConversionDataResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        response_code: str = None,
        response_description: str = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The status code. A value of OK indicates that the request is successful. For other error codes, see [Error codes](https://www.alibabacloud.com/help/zh/doc-detail/180674.html).
        self.response_code = response_code
        # The description of the status code.
        self.response_description = response_description

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.response_code is not None:
            result['ResponseCode'] = self.response_code

        if self.response_description is not None:
            result['ResponseDescription'] = self.response_description

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('ResponseCode') is not None:
            self.response_code = m.get('ResponseCode')

        if m.get('ResponseDescription') is not None:
            self.response_description = m.get('ResponseDescription')

        return self

