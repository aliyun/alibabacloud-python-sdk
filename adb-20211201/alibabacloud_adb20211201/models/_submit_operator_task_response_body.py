# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class SubmitOperatorTaskResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.SubmitOperatorTaskResponseBodyData = None,
        request_id: str = None,
    ):
        # The response data.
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
            temp_model = main_models.SubmitOperatorTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class SubmitOperatorTaskResponseBodyData(DaraModel):
    def __init__(
        self,
        created_at: str = None,
        error: Any = None,
        items: Any = None,
        operator: str = None,
        status: str = None,
        success: bool = None,
        summary: Any = None,
        task_id: str = None,
        trace_id: str = None,
        updated_at: str = None,
        usage: Any = None,
        version: str = None,
    ):
        # The time when the task was created. The time is in ISO 8601 format with second precision and in the UTC+8 time zone. It is returned only when the operation is successful.
        self.created_at = created_at
        # The error message.
        self.error = error
        # The list data.
        self.items = items
        # The name of the operator accepted for the task. It is returned only when the operation is successful.
        self.operator = operator
        # The aggregated status of the task. PENDING indicates that all items are waiting to be processed. RUNNING indicates that there are still items waiting to be processed or running. SUCCEEDED, FAILED, and CANCELLED indicate that all items are successful, failed, and canceled, respectively. PARTIAL indicates other mixed terminal states. The terminal states are SUCCEEDED, PARTIAL, FAILED, and CANCELLED. The acceptance response is usually PENDING.
        self.status = status
        # Indicates whether the business operation is successful. If the value is true, the task snapshot is returned. If the value is false, a business error envelope is returned, and Data only contains Success, TraceId, and Error. The HTTP status code remains 200.
        self.success = success
        # The summary.
        self.summary = summary
        # The task ID. The format is an opaque random value of op_ followed by 32 hexadecimal characters (35 characters in total). This ID is used for subsequent progress queries and cancellations. It is returned only when the operation is successful.
        self.task_id = task_id
        # The backend Tracing Analysis ID. The format is tr_ followed by 12 hexadecimal characters. It is returned for both successful and failed business operations.
        self.trace_id = trace_id
        # The time when the task was last updated. The value is the maximum update time of the task and all items. The time is in ISO 8601 format with second precision and in the UTC+8 time zone. It is returned only when the operation is successful.
        self.updated_at = updated_at
        # The usage statistics.
        self.usage = usage
        # The version of the operator accepted for the task. It is returned only when the operation is successful.
        self.version = version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.error is not None:
            result['Error'] = self.error

        if self.items is not None:
            result['Items'] = self.items

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        if self.summary is not None:
            result['Summary'] = self.summary

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.trace_id is not None:
            result['TraceId'] = self.trace_id

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        if self.usage is not None:
            result['Usage'] = self.usage

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('Items') is not None:
            self.items = m.get('Items')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('Summary') is not None:
            self.summary = m.get('Summary')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TraceId') is not None:
            self.trace_id = m.get('TraceId')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        if m.get('Usage') is not None:
            self.usage = m.get('Usage')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

