# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dataworks_public20240518 import models as main_models
from darabonba.model import DaraModel

class GetUpdateTaskResultResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        result: main_models.GetUpdateTaskResultResponseBodyResult = None,
    ):
        # The request ID. You can use this ID to locate the logs for this query.
        self.request_id = request_id
        # The task update result.
        self.result = result

    def validate(self):
        if self.result:
            self.result.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.result is not None:
            result['Result'] = self.result.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Result') is not None:
            temp_model = main_models.GetUpdateTaskResultResponseBodyResult()
            self.result = temp_model.from_map(m.get('Result'))

        return self

class GetUpdateTaskResultResponseBodyResult(DaraModel):
    def __init__(
        self,
        failure_message: str = None,
        status: str = None,
    ):
        # The reason for the task update failure.
        self.failure_message = failure_message
        # The update status. Valid values:
        # - Updating: The update is in progress.
        # - Updated: The update succeeded.
        # - UpdateFailed: The update failed.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.failure_message is not None:
            result['FailureMessage'] = self.failure_message

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FailureMessage') is not None:
            self.failure_message = m.get('FailureMessage')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

