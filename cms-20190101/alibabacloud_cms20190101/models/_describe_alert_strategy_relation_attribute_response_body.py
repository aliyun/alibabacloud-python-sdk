# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_cms20190101 import models as main_models
from darabonba.model import DaraModel

class DescribeAlertStrategyRelationAttributeResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.AlertStrategyRelation = None,
        message: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The business result code. The string `200` is returned when the request is processed successfully. The success example for this field and the failure example with the business code `400` for `Message` correspond to two separate requests when you invoke the API. For success messages, refer to the response returned when you successfully invoke the API. The mixed example assembled by the supporting tool is provided only to demonstrate the values of each field.
        self.code = code
        # The association record between the alert rule and the notification policy, which includes the alert rule name and the notification policy UUID.
        self.data = data
        # The error message returned when the request fails. This field is usually omitted when the business processing succeeds. The field example applies to a parameter validation failure scenario where the HTTP status code is 200 and the business code is the string `400`. The business field snippet in this failure response is `{"Code":"400","Message":"invalid request paramter"}`.
        self.message = message
        # Id of the request
        self.request_id = request_id
        # Indicates whether the request is processed successfully. A value of true indicates success, and a value of false indicates failure.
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
            temp_model = main_models.AlertStrategyRelation()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

