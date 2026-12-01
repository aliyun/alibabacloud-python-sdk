# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_aisc20260101 import models as main_models
from darabonba.model import DaraModel

class TestConnectivityResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.TestConnectivityResponseBodyData = None,
        request_id: str = None,
    ):
        # The result details of the connectivity test.
        self.data = data
        # The unique identifier of the request, used for troubleshooting and log tracing.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.TestConnectivityResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class TestConnectivityResponseBodyData(DaraModel):
    def __init__(
        self,
        check_id: str = None,
        latency_ms: int = None,
        verify_message: str = None,
        verify_status: str = None,
    ):
        # The tracking identifier of the connectivity test. The system generates this value for the first call. For polling calls, this value is the same as the CheckId in the request.
        self.check_id = check_id
        # The end-to-end latency of the target service response, in milliseconds. This value may be 0 or not returned when VerifyStatus is checking.
        self.latency_ms = latency_ms
        # The detailed information of the verification result. When VerifyStatus is verified, this value is a snippet of the response returned by the target service. When VerifyStatus is failed, this value describes the error cause, such as authentication failure, timeout, or empty response.
        self.verify_message = verify_message
        # The current status of the connectivity verification.
        self.verify_status = verify_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.check_id is not None:
            result['CheckId'] = self.check_id

        if self.latency_ms is not None:
            result['LatencyMs'] = self.latency_ms

        if self.verify_message is not None:
            result['VerifyMessage'] = self.verify_message

        if self.verify_status is not None:
            result['VerifyStatus'] = self.verify_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CheckId') is not None:
            self.check_id = m.get('CheckId')

        if m.get('LatencyMs') is not None:
            self.latency_ms = m.get('LatencyMs')

        if m.get('VerifyMessage') is not None:
            self.verify_message = m.get('VerifyMessage')

        if m.get('VerifyStatus') is not None:
            self.verify_status = m.get('VerifyStatus')

        return self

