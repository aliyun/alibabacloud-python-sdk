# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class ListEmbodiedOperatorTasksResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListEmbodiedOperatorTasksResponseBodyItems] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The list of task summaries that match the filter conditions for the current tenant. For specific fields, refer to the additional response parameter descriptions.
        # 
        # This parameter is required.
        self.items = items
        # The actual page size used for the current page. Valid values: `1` to `100`.
        # 
        # This parameter is required.
        self.max_results = max_results
        # The pagination token for the next page. The value is `null` if the current page is the last page.
        self.next_token = next_token
        # The request ID, which is used for Tracing Analysis and troubleshooting.
        # 
        # This parameter is required.
        self.request_id = request_id
        # Specifies whether the operation is successful. A value of `true` indicates success. If the operation fails, an error response is returned.
        # 
        # This parameter is required.
        self.success = success

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListEmbodiedOperatorTasksResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class ListEmbodiedOperatorTasksResponseBodyItems(DaraModel):
    def __init__(
        self,
        cancel_requested: bool = None,
        created_at: int = None,
        error_code: str = None,
        name: str = None,
        operator_id: str = None,
        resolved_version: str = None,
        result_status: str = None,
        state: str = None,
        task_id: str = None,
        updated_at: int = None,
    ):
        # Indicates whether a cancellation request has been accepted. A value of `true` does not mean that the remote execution has stopped.
        # 
        # This parameter is required.
        self.cancel_requested = cancel_requested
        # The acceptance time of the task. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.created_at = created_at
        # The public error code for the task failure reason. The value is `null` if no task error occurs.
        self.error_code = error_code
        # The display name of the task. If Name is not specified during creation, TaskId is returned.
        self.name = name
        # The unique identifier of the operator used by the task.
        # 
        # This parameter is required.
        self.operator_id = operator_id
        # The operator version fixed at the time of acceptance.
        # 
        # This parameter is required.
        self.resolved_version = resolved_version
        # The readiness status of the artifact, which is independent of the execution status. Valid values: `pending` (waiting for results), `available` (readable), `unavailable` (no available artifacts), and `failed` (archiving failed).
        # 
        # This parameter is required.
        self.result_status = result_status
        # The execution status of the task. Valid values: `accepted`, `submitting`, `queued`, `running`, `cancelling`, `succeeded`, `failed`, `cancelled`, and `unknown`.
        # 
        # This parameter is required.
        self.state = state
        # The unique identifier of the task. The format is `opt_` followed by 32 lowercase hexadecimal characters.
        # 
        # This parameter is required.
        self.task_id = task_id
        # The last update time of the task status. The value is a UNIX timestamp in milliseconds.
        # 
        # This parameter is required.
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cancel_requested is not None:
            result['CancelRequested'] = self.cancel_requested

        if self.created_at is not None:
            result['CreatedAt'] = self.created_at

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.name is not None:
            result['Name'] = self.name

        if self.operator_id is not None:
            result['OperatorId'] = self.operator_id

        if self.resolved_version is not None:
            result['ResolvedVersion'] = self.resolved_version

        if self.result_status is not None:
            result['ResultStatus'] = self.result_status

        if self.state is not None:
            result['State'] = self.state

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.updated_at is not None:
            result['UpdatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CancelRequested') is not None:
            self.cancel_requested = m.get('CancelRequested')

        if m.get('CreatedAt') is not None:
            self.created_at = m.get('CreatedAt')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('OperatorId') is not None:
            self.operator_id = m.get('OperatorId')

        if m.get('ResolvedVersion') is not None:
            self.resolved_version = m.get('ResolvedVersion')

        if m.get('ResultStatus') is not None:
            self.result_status = m.get('ResultStatus')

        if m.get('State') is not None:
            self.state = m.get('State')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('UpdatedAt') is not None:
            self.updated_at = m.get('UpdatedAt')

        return self

