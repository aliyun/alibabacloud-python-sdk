# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_maxcompute20220104 import models as main_models
from darabonba.model import DaraModel

class ListUsersInfoByProjectResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_msg: str = None,
        http_code: int = None,
        request_id: str = None,
        user_info: List[main_models.ListUsersInfoByProjectResponseBodyUserInfo] = None,
    ):
        # The error code returned when the call fails.
        self.error_code = error_code
        # The error message returned when the call fails.
        self.error_msg = error_msg
        # The HTTP status code returned for an error response, such as a parameter validation failure.
        self.http_code = http_code
        # The ID of the request. You can use the request ID to query request logs and troubleshoot issues.
        self.request_id = request_id
        # The list of project members.
        self.user_info = user_info

    def validate(self):
        if self.user_info:
            for v1 in self.user_info:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['errorCode'] = self.error_code

        if self.error_msg is not None:
            result['errorMsg'] = self.error_msg

        if self.http_code is not None:
            result['httpCode'] = self.http_code

        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['userInfo'] = []
        if self.user_info is not None:
            for k1 in self.user_info:
                result['userInfo'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('errorCode') is not None:
            self.error_code = m.get('errorCode')

        if m.get('errorMsg') is not None:
            self.error_msg = m.get('errorMsg')

        if m.get('httpCode') is not None:
            self.http_code = m.get('httpCode')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.user_info = []
        if m.get('userInfo') is not None:
            for k1 in m.get('userInfo'):
                temp_model = main_models.ListUsersInfoByProjectResponseBodyUserInfo()
                self.user_info.append(temp_model.from_map(k1))

        return self

class ListUsersInfoByProjectResponseBodyUserInfo(DaraModel):
    def __init__(
        self,
        id: str = None,
        name: str = None,
    ):
        # The user ID of the project member.
        self.id = id
        # The name of the user in the project.
        self.name = name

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

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        return self

