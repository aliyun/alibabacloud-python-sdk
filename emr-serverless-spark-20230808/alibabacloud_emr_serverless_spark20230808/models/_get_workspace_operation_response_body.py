# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_emr_serverless_spark20230808 import models as main_models
from darabonba.model import DaraModel

class GetWorkspaceOperationResponseBody(DaraModel):
    def __init__(
        self,
        operation: main_models.GetWorkspaceOperationResponseBodyOperation = None,
        request_id: str = None,
    ):
        # The workspace operation details.
        self.operation = operation
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.operation:
            self.operation.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.operation is not None:
            result['operation'] = self.operation.to_map()

        if self.request_id is not None:
            result['requestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('operation') is not None:
            temp_model = main_models.GetWorkspaceOperationResponseBodyOperation()
            self.operation = temp_model.from_map(m.get('operation'))

        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        return self

class GetWorkspaceOperationResponseBodyOperation(DaraModel):
    def __init__(
        self,
        description: str = None,
        end_time: int = None,
        fail_reason: str = None,
        operation_data: str = None,
        operation_id: str = None,
        operation_type: str = None,
        resource_type: str = None,
        start_time: int = None,
        state_change_reason: main_models.GetWorkspaceOperationResponseBodyOperationStateChangeReason = None,
        status: str = None,
        workspace_id: str = None,
    ):
        # The description of the operation.
        self.description = description
        # The end time of the operation.
        self.end_time = end_time
        # The failure reason.
        self.fail_reason = fail_reason
        # The operation details.
        self.operation_data = operation_data
        # The operation ID.
        self.operation_id = operation_id
        # The operation type.
        self.operation_type = operation_type
        # The resource type.
        self.resource_type = resource_type
        # The start time of the operation.
        self.start_time = start_time
        # The reason for the status change.
        self.state_change_reason = state_change_reason
        # The status of the operation.
        self.status = status
        # The workspace ID.
        self.workspace_id = workspace_id

    def validate(self):
        if self.state_change_reason:
            self.state_change_reason.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.end_time is not None:
            result['endTime'] = self.end_time

        if self.fail_reason is not None:
            result['failReason'] = self.fail_reason

        if self.operation_data is not None:
            result['operationData'] = self.operation_data

        if self.operation_id is not None:
            result['operationId'] = self.operation_id

        if self.operation_type is not None:
            result['operationType'] = self.operation_type

        if self.resource_type is not None:
            result['resourceType'] = self.resource_type

        if self.start_time is not None:
            result['startTime'] = self.start_time

        if self.state_change_reason is not None:
            result['stateChangeReason'] = self.state_change_reason.to_map()

        if self.status is not None:
            result['status'] = self.status

        if self.workspace_id is not None:
            result['workspaceId'] = self.workspace_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('endTime') is not None:
            self.end_time = m.get('endTime')

        if m.get('failReason') is not None:
            self.fail_reason = m.get('failReason')

        if m.get('operationData') is not None:
            self.operation_data = m.get('operationData')

        if m.get('operationId') is not None:
            self.operation_id = m.get('operationId')

        if m.get('operationType') is not None:
            self.operation_type = m.get('operationType')

        if m.get('resourceType') is not None:
            self.resource_type = m.get('resourceType')

        if m.get('startTime') is not None:
            self.start_time = m.get('startTime')

        if m.get('stateChangeReason') is not None:
            temp_model = main_models.GetWorkspaceOperationResponseBodyOperationStateChangeReason()
            self.state_change_reason = temp_model.from_map(m.get('stateChangeReason'))

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('workspaceId') is not None:
            self.workspace_id = m.get('workspaceId')

        return self

class GetWorkspaceOperationResponseBodyOperationStateChangeReason(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The error code.
        self.code = code
        # The error message.
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['code'] = self.code

        if self.message is not None:
            result['message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('code') is not None:
            self.code = m.get('code')

        if m.get('message') is not None:
            self.message = m.get('message')

        return self

