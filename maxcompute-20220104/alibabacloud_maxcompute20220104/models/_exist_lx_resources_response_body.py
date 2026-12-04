# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ExistLxResourcesResponseBody(DaraModel):
    def __init__(
        self,
        data: bool = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # Indicates whether a matching commodity instance exists. A value of true indicates that the instance exists. A value of false indicates that the instance does not exist. The result may be empty if the account ownership or region is missing.
        self.data = data
        # The error code returned when the call fails. The example indicates an internal server error.
        self.error_code = error_code
        # The error message returned when the call fails. The example indicates an internal server error.
        self.error_msg = error_msg
        # The HTTP status code of the error response. The example indicates that the server encountered an unexpected exception.
        self.http_code = http_code
        # The request ID of the call. You can use the ID to query request logs and troubleshoot exceptions.
        self.request_id = request_id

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

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('data') is not None:
            self.data = m.get('data')

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

