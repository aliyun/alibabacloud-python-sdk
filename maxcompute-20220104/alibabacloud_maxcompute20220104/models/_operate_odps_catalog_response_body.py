# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class OperateOdpsCatalogResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.OperateOdpsCatalogResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The response returned when the catalog API operation is successfully executed, including the HTTP status code, status text, response headers, and body.
        self.data = data
        # The error code returned when the request fails.
        self.error_code = error_code
        # The error message returned when the request fails.
        self.error_msg = error_msg
        # The HTTP status code in the API result. You can omit this field when the call is successful. For the status code of the catalog, see data.statusCode.
        self.http_code = http_code
        # The unique identifier of the API request, which can be used to troubleshoot call issues.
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
            temp_model = main_models.OperateOdpsCatalogResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class OperateOdpsCatalogResponseBodyData(DaraModel):
    def __init__(
        self,
        body: str = None,
        headers: Dict[str, str] = None,
        message: str = None,
        status_code: int = None,
    ):
        # The body string returned by the catalog. The specific structure is determined by the target API operation.
        self.body = body
        # The HTTP response headers returned by the catalog. The key is the header name and the value is the corresponding string.
        self.headers = headers
        # The HTTP status text of the catalog response. This field can be empty if the response does not provide a status text.
        self.message = message
        # The HTTP status code returned by the catalog API operation.
        self.status_code = status_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body

        if self.headers is not None:
            result['headers'] = self.headers

        if self.message is not None:
            result['message'] = self.message

        if self.status_code is not None:
            result['statusCode'] = self.status_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('headers') is not None:
            self.headers = m.get('headers')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('statusCode') is not None:
            self.status_code = m.get('statusCode')

        return self

