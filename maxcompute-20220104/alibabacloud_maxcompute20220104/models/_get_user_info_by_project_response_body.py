# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class GetUserInfoByProjectResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetUserInfoByProjectResponseBodyData = None,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
    ):
        # The information about the specified project member.
        self.data = data
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code returned for an error response. The example value indicates a parameter validation failure.
        self.http_code = http_code
        # The ID of the request. You can use this ID to query request logs and locate exceptions.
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
            temp_model = main_models.GetUserInfoByProjectResponseBodyData()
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

class GetUserInfoByProjectResponseBodyData(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
        security_level: int = None,
    ):
        # The user ID of the project member.
        self.id = id
        # The name of the user in the project.
        self.name = name
        # The security level of the project member.
        self.security_level = security_level

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.security_level is not None:
            result['securityLevel'] = self.security_level

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('securityLevel') is not None:
            self.security_level = m.get('securityLevel')

        return self

