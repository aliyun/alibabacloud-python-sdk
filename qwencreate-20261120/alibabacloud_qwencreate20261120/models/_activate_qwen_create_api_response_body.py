# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_qwencreate20261120 import models as main_models
from darabonba.model import DaraModel

class ActivateQwenCreateApiResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        data: main_models.ActivateQwenCreateApiResponseBodyData = None,
        message: str = None,
        request_id: str = None,
    ):
        # The result code of the request. `OK` indicates that the API operation has returned the activation result. Check `data.status` to determine whether the service is activated. If an error occurs, the corresponding error code is returned, such as `BAD_REQUEST`.
        self.code = code
        # The activation result for the Alibaba Cloud account to which the caller belongs. This includes the activation status and the reason description if applicable. If a RAM user calls the operation, the result of the parent Alibaba Cloud account is returned.
        self.data = data
        # The text description of `code`. The value is `success` when `code` is `OK`. If the activation fails or the order needs to be verified, check `data.failMessage`.
        self.message = message
        # The request ID of the API call. Provide this value when you troubleshoot call issues or contact technical support.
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
            temp_model = main_models.ActivateQwenCreateApiResponseBodyData()
            self.data = temp_model.from_map(m.get('data'))

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self



class ActivateQwenCreateApiResponseBodyData(DaraModel):
    def __init__(
        self,
        fail_message: str = None,
        status: str = None,
    ):
        # The reason for the failure or unsubscription when the status is `FAILED`, or the items to be verified when the status is `PENDING_CONFIRMATION`. This field is omitted when the status is `ACTIVE` or `ACTIVATING`.
        self.fail_message = fail_message
        # The activation status. Valid values:
        # - `ACTIVATING`: The activation is being processed.
        # - `ACTIVE`: The service is activated.
        # - `FAILED`: The activation failed or the service has been unsubscribed.
        # - `PENDING_CONFIRMATION`: The order placement or activation result is not confirmed. Contact technical support to verify the original order.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fail_message is not None:
            result['failMessage'] = self.fail_message

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('failMessage') is not None:
            self.fail_message = m.get('failMessage')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

