# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class GetDashboardExecutionResponseBody(DaraModel):
    def __init__(
        self,
        auto_pin_status: str = None,
        deadline_at: int = None,
        error: main_models.GetDashboardExecutionResponseBodyError = None,
        execution_id: str = None,
        finished_at: int = None,
        gmt_create: int = None,
        query_id: str = None,
        request_id: str = None,
        status: str = None,
        version: str = None,
    ):
        # This parameter is returned only when the execution is submitted with `AutoPin=true` (strictly read-only computation). Valid values: `PENDING`, `PINNED`, `SUPERSEDED`, and `FAILED`.
        self.auto_pin_status = auto_pin_status
        # The latest time by which the execution must be completed. The value is a UNIX timestamp in milliseconds. If the execution is not completed within this time limit, the status is `EXPIRED`.
        self.deadline_at = deadline_at
        # The error details when the execution fails, is canceled, or times out. This parameter is empty or not returned if no error occurs.
        self.error = error
        # The unique identifier of the query execution.
        self.execution_id = execution_id
        # The time when the execution reaches a terminal state. The value is a UNIX timestamp in milliseconds. This parameter is empty or not returned if the execution is not completed.
        self.finished_at = finished_at
        # The time when the execution record was created. The value is a UNIX timestamp in milliseconds.
        self.gmt_create = gmt_create
        # The ID of the logical query that corresponds to the execution.
        self.query_id = query_id
        # The unique identity of the request. It is used for Tracing Analysis and troubleshooting.
        self.request_id = request_id
        # The current execution status. Valid values: `QUEUED`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLED`, and `EXPIRED`.
        self.status = status
        # The dashboard version number specified when the execution was submitted.
        self.version = version

    def validate(self):
        if self.error:
            self.error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_pin_status is not None:
            result['AutoPinStatus'] = self.auto_pin_status

        if self.deadline_at is not None:
            result['DeadlineAt'] = self.deadline_at

        if self.error is not None:
            result['Error'] = self.error.to_map()

        if self.execution_id is not None:
            result['ExecutionId'] = self.execution_id

        if self.finished_at is not None:
            result['FinishedAt'] = self.finished_at

        if self.gmt_create is not None:
            result['GmtCreate'] = self.gmt_create

        if self.query_id is not None:
            result['QueryId'] = self.query_id

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.version is not None:
            result['Version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoPinStatus') is not None:
            self.auto_pin_status = m.get('AutoPinStatus')

        if m.get('DeadlineAt') is not None:
            self.deadline_at = m.get('DeadlineAt')

        if m.get('Error') is not None:
            temp_model = main_models.GetDashboardExecutionResponseBodyError()
            self.error = temp_model.from_map(m.get('Error'))

        if m.get('ExecutionId') is not None:
            self.execution_id = m.get('ExecutionId')

        if m.get('FinishedAt') is not None:
            self.finished_at = m.get('FinishedAt')

        if m.get('GmtCreate') is not None:
            self.gmt_create = m.get('GmtCreate')

        if m.get('QueryId') is not None:
            self.query_id = m.get('QueryId')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Version') is not None:
            self.version = m.get('Version')

        return self

class GetDashboardExecutionResponseBodyError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        retryable: bool = None,
        upstream_code: str = None,
    ):
        # The normalized diagnostic error code for the query execution failure. Valid values: `EXECUTION_EXPIRED`, `EXECUTION_CANCELLED`, `CONNECTOR_THROTTLED`, `CONNECTOR_TIMEOUT`, `CONNECTOR_ERROR`, `RESULT_SCHEMA_MISMATCH`, `RESULT_BUDGET_EXCEEDED`, and `EXECUTION_FAILED`.
        self.code = code
        # The human-readable description of the failure cause.
        self.message = message
        # Indicates whether the error is a retryable fault. A value of `true` indicates that the error is retryable. A value of `false` indicates that you must modify the query or configuration.
        self.retryable = retryable
        # The raw error code from the upstream service.
        self.upstream_code = upstream_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.retryable is not None:
            result['Retryable'] = self.retryable

        if self.upstream_code is not None:
            result['UpstreamCode'] = self.upstream_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Retryable') is not None:
            self.retryable = m.get('Retryable')

        if m.get('UpstreamCode') is not None:
            self.upstream_code = m.get('UpstreamCode')

        return self

