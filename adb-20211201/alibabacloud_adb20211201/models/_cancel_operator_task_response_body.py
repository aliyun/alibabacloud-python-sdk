# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class CancelOperatorTaskResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.CancelOperatorTaskResponseBodyData = None,
        request_id: str = None,
    ):
        # The returned data.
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
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.CancelOperatorTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CancelOperatorTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        error: Any = None,
        results: Any = None,
        status: str = None,
        success: bool = None,
        task_id: str = None,
        trace_id: str = None,
    ):
        # The error message.
        self.error = error
        # The list of cancellation results.
        self.results = results
        # The recalculated aggregated status of the task after cancellation. Valid values: PENDING, RUNNING, SUCCEEDED, PARTIAL, FAILED, and CANCELLED. If there are still pending or running items, the value is RUNNING. If all items are canceled, the value is CANCELLED. If there is a mix of terminal states, the value is PARTIAL. It is returned only when the operation is successful.
        self.status = status
        # Indicates whether the business operation is successful. If the value is true, the cancellation results for individual items are returned. If the value is false, a business error envelope is returned. In this case, Data contains only Success, TraceId, and Error, and the HTTP status code remains 200. The failure to cancel a single item does not count as a business failure and is indicated by Results[].CancelResult.
        self.success = success
        # The ID of the task, in the format of op_ followed by a 32-character hexadecimal string, totaling 35 characters. It is returned only when the operation is successful.
        self.task_id = task_id
        # The backend Tracing Analysis ID, in the format of tr_ followed by a 12-character hexadecimal string. It is returned for both successful and failed business operations.
        self.trace_id = trace_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error is not None:
            result['Error'] = self.error

        if self.results is not None:
            result['Results'] = self.results

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.trace_id is not None:
            result['TraceId'] = self.trace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('Results') is not None:
            self.results = m.get('Results')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TraceId') is not None:
            self.trace_id = m.get('TraceId')

        return self

