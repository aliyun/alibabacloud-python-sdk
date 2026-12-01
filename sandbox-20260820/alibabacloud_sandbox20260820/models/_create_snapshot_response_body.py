# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_sandbox20260820 import models as main_models
from darabonba.model import DaraModel

class CreateSnapshotResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        http_status_code: int = None,
        message: str = None,
        request_id: str = None,
        snapshot: main_models.E2BSnapshot = None,
        success: bool = None,
    ):
        # The response code. The value is 200 if the request is successful.
        self.code = code
        # The HTTP status code. The value is 200 if the request is successful.
        self.http_status_code = http_status_code
        # The response message. The value is success if the request is successful.
        self.message = message
        # The unique identifier of the request.
        self.request_id = request_id
        # The information about the created snapshot.
        self.snapshot = snapshot
        # Indicates whether the request is successful. A value of false indicates that the request failed.
        self.success = success

    def validate(self):
        if self.snapshot:
            self.snapshot.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.http_status_code is not None:
            result['httpStatusCode'] = self.http_status_code

        if self.message is not None:
            result['message'] = self.message

        if self.request_id is not None:
            result['requestId'] = self.request_id

        if self.snapshot is not None:
            result['snapshot'] = self.snapshot.to_map()

        if self.success is not None:
            result['success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('httpStatusCode') is not None:
            self.http_status_code = m.get('httpStatusCode')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        if m.get('snapshot') is not None:
            temp_model = main_models.E2BSnapshot()
            self.snapshot = temp_model.from_map(m.get('snapshot'))

        if m.get('success') is not None:
            self.success = m.get('success')

        return self

