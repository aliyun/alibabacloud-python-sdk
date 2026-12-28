# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class VerifyItsmOperatorResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.VerifyItsmOperatorResponseBodyData = None,
        request_id: str = None,
    ):
        # The operator information returned after the verification code is verified. The information includes the operator name and operation token.
        self.data = data
        # Id of the request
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
            temp_model = main_models.VerifyItsmOperatorResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class VerifyItsmOperatorResponseBodyData(DaraModel):
    def __init__(
        self,
        operator: str = None,
        token: str = None,
    ):
        # The name of the contact who passed the verification code check.
        self.operator = operator
        # The operation token issued after the verification code is verified. This token is used to identify the operator in subsequent event operations.
        self.token = token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.operator is not None:
            result['operator'] = self.operator

        if self.token is not None:
            result['token'] = self.token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('operator') is not None:
            self.operator = m.get('operator')

        if m.get('token') is not None:
            self.token = m.get('token')

        return self

