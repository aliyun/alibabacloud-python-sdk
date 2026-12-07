# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_wyota20210420 import models as main_models
from darabonba.model import DaraModel

class GetRightsDashboardResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.GetRightsDashboardResponseBodyData = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The status code that indicates the business processing result. If the call fails, you can use this code along with the error message for troubleshooting.
        self.code = code
        # The privilege information.
        self.data = data
        # The HTTP status code.
        self.http_status_code = http_status_code
        # The error message returned when the call fails.
        self.message = message
        # The request ID used to locate the call.
        self.request_id = request_id
        # Indicates whether the call is successful. true indicates success, and false indicates failure.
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

        if self.http_status_code is not None:
            result['HttpStatusCode'] = self.http_status_code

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
            temp_model = main_models.GetRightsDashboardResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('HttpStatusCode') is not None:
            self.http_status_code = m.get('HttpStatusCode')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class GetRightsDashboardResponseBodyData(DaraModel):
    def __init__(
        self,
        activate_failed_count: int = None,
        near_expire_count: int = None,
        wait_activate_count: int = None,
    ):
        # The number of privileges that failed to activate.
        self.activate_failed_count = activate_failed_count
        # The number of privileges nearing expiration.
        self.near_expire_count = near_expire_count
        # The number of privileges pending activation.
        self.wait_activate_count = wait_activate_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.activate_failed_count is not None:
            result['ActivateFailedCount'] = self.activate_failed_count

        if self.near_expire_count is not None:
            result['NearExpireCount'] = self.near_expire_count

        if self.wait_activate_count is not None:
            result['WaitActivateCount'] = self.wait_activate_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActivateFailedCount') is not None:
            self.activate_failed_count = m.get('ActivateFailedCount')

        if m.get('NearExpireCount') is not None:
            self.near_expire_count = m.get('NearExpireCount')

        if m.get('WaitActivateCount') is not None:
            self.wait_activate_count = m.get('WaitActivateCount')

        return self

