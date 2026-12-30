# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Any

from alibabacloud_adb20211201 import models as main_models
from darabonba.model import DaraModel

class GetOperatorTaskResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.GetOperatorTaskResponseBodyData = None,
        request_id: str = None,
    ):
        self.data = data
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
            temp_model = main_models.GetOperatorTaskResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetOperatorTaskResponseBodyData(DaraModel):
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
        self.created_at = created_at
        self.error = error
        self.items = items
        self.operator = operator
        self.status = status
        self.success = success
        self.summary = summary
        self.task_id = task_id
        self.trace_id = trace_id
        self.updated_at = updated_at
        self.usage = usage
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

