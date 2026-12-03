# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from darabonba.model import DaraModel

class QueryDataAnalysisGraphResponseBody(DaraModel):
    def __init__(
        self,
        data: Any = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        is_success: bool = None,
        ok: bool = None,
        request_id: str = None,
    ):
        # The payload of the graph query result. A full graph query returns an object that contains the ok and data fields. The data field contains the nodes (node list) and edges (edge list) fields. An incremental operation returns the result of the corresponding operation. For example, the datasources operation returns a pagination structure that includes the records, total, size, and page fields, and the domains operation returns a domains list.
        self.data = data
        # The error code. This field is not returned if the call is successful. If the call fails, a specific error code is returned to help identify the cause of the error.
        self.error_code = error_code
        # The error message. This field is not returned if the call is successful. If the call fails, a readable error description is returned.
        self.error_msg = error_msg
        # The business status code. This field is not returned if the call is successful. If the call fails, the corresponding HTTP error code is returned, such as 400, 403, 404, or 500.
        self.http_code = http_code
        # Indicates whether the call is successful. A value of true indicates success, and a value of false indicates failure. If the call fails, use the errorCode and errorMsg fields to identify the cause.
        self.is_success = is_success
        # Indicates whether the graph query is successful. A value of true indicates that the upstream graph service returned a successful result.
        self.ok = ok
        # The request ID. This ID uniquely identifies the request and can be used for troubleshooting and log association.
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

        if self.is_success is not None:
            result['isSuccess'] = self.is_success

        if self.ok is not None:
            result['ok'] = self.ok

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

        if m.get('isSuccess') is not None:
            self.is_success = m.get('isSuccess')

        if m.get('ok') is not None:
            self.ok = m.get('ok')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

