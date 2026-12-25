# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_apig20240327 import models as main_models
from darabonba.model import DaraModel

class UpdateNetworkAccessResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.UpdateNetworkAccessResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The response status code.
        self.code = code
        # The change result of the multi-tenant gateway. A successful request only indicates that the request is accepted or the original operation is returned. Check whether the status in the summary is Succeeded to confirm completion. The original response is retained for common gateways.
        self.data = data
        # The response message.
        self.message = message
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
        if self.code is not None:
            result['code'] = self.code

        if self.data is not None:
            result['data'] = self.data.to_map()

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('data') is not None:
            temp_model = main_models.UpdateNetworkAccessResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class UpdateNetworkAccessResponseBodyData(DaraModel):
    def __init__(
        self,
        network_access_operation: main_models.GatewayNetworkAccessOperation = None,
    ):
        self.network_access_operation = network_access_operation

    def validate(self):
        if self.network_access_operation:
            self.network_access_operation.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.network_access_operation is not None:
            result['networkAccessOperation'] = self.network_access_operation.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('networkAccessOperation') is not None:
            temp_model = main_models.GatewayNetworkAccessOperation()
            self.network_access_operation = temp_model.from_map(m.get('networkAccessOperation'))

        return self

