# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_health20261215 import models as main_models
from darabonba.model import DaraModel

class GetIncidentApiGrayStatusResponseBody(DaraModel):
    def __init__(
        self,
        code: int = None,
        data: main_models.GetIncidentApiGrayStatusResponseBodyData = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        self.code = code
        # OpenAPI灰度状态
        self.data = data
        self.message = message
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
        if self.code is not None:
            result['Code'] = self.code

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Data') is not None:
            temp_model = main_models.GetIncidentApiGrayStatusResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetIncidentApiGrayStatusResponseBodyData(DaraModel):
    def __init__(
        self,
        open_api_enabled: bool = None,
        uid: str = None,
    ):
        # 是否在OpenAPI灰度内
        self.open_api_enabled = open_api_enabled
        self.uid = uid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.open_api_enabled is not None:
            result['OpenApiEnabled'] = self.open_api_enabled

        if self.uid is not None:
            result['Uid'] = self.uid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('OpenApiEnabled') is not None:
            self.open_api_enabled = m.get('OpenApiEnabled')

        if m.get('Uid') is not None:
            self.uid = m.get('Uid')

        return self

