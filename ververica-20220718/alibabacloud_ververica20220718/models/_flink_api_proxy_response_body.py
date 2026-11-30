# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FlinkApiProxyResponseBody(DaraModel):
    def __init__(
        self,
        data: str = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        # - If the success parameter is set to true, the result of the proxy request is returned.
        # 
        # - If the success parameter is set to false, an empty value is returned.
        self.data = data
        # - If the success parameter is set to false, the business error code is returned.
        #  
        # - If the success parameter is set to true, an empty value is returned.
        self.error_code = error_code
        # - If the success parameter is set to false, the business error message is returned.
        # 
        # - If the success parameter is set to true, an empty value is returned.
        self.error_message = error_message
        # The HTTP status code. The value is fixed as 200.
        self.http_code = http_code
        # The request ID.
        self.request_id = request_id
        # Indicates whether the business request is successful.
        self.success = success

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['data'] = self.data

        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_message is not None:
            result['errorMessage'] = self.error_message

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMessage') is not None:
            self.error_message = m.get('errorMessage')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

