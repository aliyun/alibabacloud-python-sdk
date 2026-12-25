# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dms_enterprise20181101 import models as main_models
from darabonba.model import DaraModel

class TestInstanceConnectionResponseBody(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
        ping_result: main_models.TestInstanceConnectionResponseBodyPingResult = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The error code returned if an exception occurs during the request.
        self.error_code = error_code
        # The error message returned if the call fails.
        self.error_message = error_message
        # The returned result.
        self.ping_result = ping_result
        # The request ID.
        self.request_id = request_id
        # Indicates whether the request is successful.
        self.success = success

    def validate(self):
        if self.ping_result:
            self.ping_result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        if self.ping_result is not None:
            result['PingResult'] = self.ping_result.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        if m.get('PingResult') is not None:
            temp_model = main_models.TestInstanceConnectionResponseBodyPingResult()
            self.ping_result = temp_model.from_map(m.get('PingResult'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class TestInstanceConnectionResponseBodyPingResult(DaraModel):
    def __init__(
        self,
        error_type: str = None,
        message: str = None,
        success: bool = None,
        title: str = None,
    ):
        # The error type.
        self.error_type = error_type
        # The error message returned if the execution fails.
        self.message = message
        # Indicates whether the request is successful. Valid values:
        # - **true**: The request is successful.
        # - **false**: The request fails.
        self.success = success
        # The title.
        self.title = title

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_type is not None:
            result['ErrorType'] = self.error_type

        if self.message is not None:
            result['Message'] = self.message

        if self.success is not None:
            result['Success'] = self.success

        if self.title is not None:
            result['Title'] = self.title

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorType') is not None:
            self.error_type = m.get('ErrorType')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Title') is not None:
            self.title = m.get('Title')

        return self

