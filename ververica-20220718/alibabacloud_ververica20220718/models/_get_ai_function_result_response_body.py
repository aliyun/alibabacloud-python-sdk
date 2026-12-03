# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_ververica20220718 import models as main_models
from darabonba.model import DaraModel

class GetAiFunctionResultResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetAiFunctionResultResponseBodyData = None,
        error_code: str = None,
        error_message: str = None,
        http_code: int = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.data = data
        self.error_code = error_code
        self.error_message = error_message
        self.http_code = http_code
        self.request_id = request_id
        self.success = success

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
            temp_model = main_models.GetAiFunctionResultResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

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

class GetAiFunctionResultResponseBodyData(DaraModel):
    def __init__(
        self,
        dt: str = None,
        function_name: str = None,
        function_version: str = None,
        outputs: Dict[str, str] = None,
        request_id: str = None,
        status: str = None,
    ):
        self.dt = dt
        self.function_name = function_name
        self.function_version = function_version
        self.outputs = outputs
        self.request_id = request_id
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dt is not None:
            result['dt'] = self.dt

        if self.function_name is not None:
            result['functionName'] = self.function_name

        if self.function_version is not None:
            result['functionVersion'] = self.function_version

        if self.outputs is not None:
            result['outputs'] = self.outputs

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('dt') is not None:
            self.dt = m.get('dt')

        if m.get('functionName') is not None:
            self.function_name = m.get('functionName')

        if m.get('functionVersion') is not None:
            self.function_version = m.get('functionVersion')

        if m.get('outputs') is not None:
            self.outputs = m.get('outputs')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

