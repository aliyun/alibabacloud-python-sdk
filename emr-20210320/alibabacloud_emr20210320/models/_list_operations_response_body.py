# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_emr20210320 import models as main_models
from darabonba.model import DaraModel

class ListOperationsResponseBody(DaraModel):
    def __init__(
        self,
        max_results: int = None,
        next_token: str = None,
        operations: List[main_models.ListOperationsResponseBodyOperations] = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The maximum number of records returned for the current request.
        self.max_results = max_results
        # The token that indicates the position of the next read. An empty value indicates that all data has been read.
        self.next_token = next_token
        # The list of operations.
        self.operations = operations
        # The request ID.
        self.request_id = request_id
        # The total number of records that meet the conditions of the current request.
        self.total_count = total_count

    def validate(self):
        if self.operations:
            for v1 in self.operations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        result['Operations'] = []
        if self.operations is not None:
            for k1 in self.operations:
                result['Operations'].append(k1.to_map() if k1 else None)

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        self.operations = []
        if m.get('Operations') is not None:
            for k1 in m.get('Operations'):
                temp_model = main_models.ListOperationsResponseBodyOperations()
                self.operations.append(temp_model.from_map(k1))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListOperationsResponseBodyOperations(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        cost_time: int = None,
        create_time: int = None,
        description: str = None,
        end_time: int = None,
        operate_user_id: str = None,
        operation_data: main_models.OperationData = None,
        operation_id: str = None,
        operation_state: str = None,
        operation_status: str = None,
        operation_type: str = None,
        parent_activity_id: str = None,
        progress: int = None,
        start_time: int = None,
        state_change_reason: main_models.StateChangeReason = None,
        status_summary: str = None,
        support_actions: List[str] = None,
        target_resource_ids: str = None,
        target_resource_type: str = None,
    ):
        # The cluster ID.
        self.cluster_id = cluster_id
        # The time consumed by the operation, in milliseconds.
        self.cost_time = cost_time
        # The time when the operation was created. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The description.
        self.description = description
        # The time when the operation ended. The value is a UNIX timestamp in milliseconds.
        self.end_time = end_time
        # The ID of the user who performed the operation.
        self.operate_user_id = operate_user_id
        # The cluster operation data.
        self.operation_data = operation_data
        # The operation ID.
        self.operation_id = operation_id
        # The operation status. Valid values:
        # - HUMAN_PROCESSING: Pending manual processing.
        # - COMPLETED: Completed.
        # - FAILED: Failed.
        # - IN_PROGRESS: In progress.
        # - RUNNING: Running.
        # - TERMINATED: Terminated.
        self.operation_state = operation_state
        # The operation status. Valid values:
        # 
        # - HUMAN_PROCESSING
        # - COMPLETED
        # - FAILED
        # - IN_PROGRESS
        self.operation_status = operation_status
        # The operation type. Valid values:
        # 
        # - RELEASE_CLUSTER
        # - CREATE_CLUSTER
        # - DEPLOY_SERVICE_FOR_CREATE_CLUSTER
        # - RESIZE_CLUSTER
        # - ELASTIC_RELEASE_CLUSTER_HOST_GROUP_GRACEFULLY
        # - ELASTIC_RELEASE_CLUSTER_HOST_GROUP
        # - REPLACE_DISK
        # - MODIFY_CLUSTER_SERVICE_CONFIG
        # - CLUSTER_SERVICE_ACTION
        # - REPLACE_DISK_FOR_ADMIN
        # - RESTART_CLUSTER_HOST_GROUP
        # - RESTART_CLUSTER_HOST
        # - RESIZE_CLUSTER_DISK
        # - RESIZE_HOST_DISK
        # - CREATE_ORDER
        # - QUERY_PRICE
        self.operation_type = operation_type
        # The ID of the parent activity.
        self.parent_activity_id = parent_activity_id
        # The current progress of the operation in percentage. Valid values: 0 to 100.
        self.progress = progress
        # The time when the operation started. The value is a UNIX timestamp in milliseconds.
        self.start_time = start_time
        # The reason for the failure.
        self.state_change_reason = state_change_reason
        # The additional information about the operation status. For example, if a failed task exists, the value is EXIST_FAILED_TASK.
        self.status_summary = status_summary
        # The list of supported operations.
        self.support_actions = support_actions
        # The resource instances.
        self.target_resource_ids = target_resource_ids
        # The target resource type.
        self.target_resource_type = target_resource_type

    def validate(self):
        if self.operation_data:
            self.operation_data.validate()
        if self.state_change_reason:
            self.state_change_reason.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.cost_time is not None:
            result['CostTime'] = self.cost_time

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.operate_user_id is not None:
            result['OperateUserId'] = self.operate_user_id

        if self.operation_data is not None:
            result['OperationData'] = self.operation_data.to_map()

        if self.operation_id is not None:
            result['OperationId'] = self.operation_id

        if self.operation_state is not None:
            result['OperationState'] = self.operation_state

        if self.operation_status is not None:
            result['OperationStatus'] = self.operation_status

        if self.operation_type is not None:
            result['OperationType'] = self.operation_type

        if self.parent_activity_id is not None:
            result['ParentActivityId'] = self.parent_activity_id

        if self.progress is not None:
            result['Progress'] = self.progress

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.state_change_reason is not None:
            result['StateChangeReason'] = self.state_change_reason.to_map()

        if self.status_summary is not None:
            result['StatusSummary'] = self.status_summary

        if self.support_actions is not None:
            result['SupportActions'] = self.support_actions

        if self.target_resource_ids is not None:
            result['TargetResourceIds'] = self.target_resource_ids

        if self.target_resource_type is not None:
            result['TargetResourceType'] = self.target_resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('CostTime') is not None:
            self.cost_time = m.get('CostTime')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('OperateUserId') is not None:
            self.operate_user_id = m.get('OperateUserId')

        if m.get('OperationData') is not None:
            temp_model = main_models.OperationData()
            self.operation_data = temp_model.from_map(m.get('OperationData'))

        if m.get('OperationId') is not None:
            self.operation_id = m.get('OperationId')

        if m.get('OperationState') is not None:
            self.operation_state = m.get('OperationState')

        if m.get('OperationStatus') is not None:
            self.operation_status = m.get('OperationStatus')

        if m.get('OperationType') is not None:
            self.operation_type = m.get('OperationType')

        if m.get('ParentActivityId') is not None:
            self.parent_activity_id = m.get('ParentActivityId')

        if m.get('Progress') is not None:
            self.progress = m.get('Progress')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('StateChangeReason') is not None:
            temp_model = main_models.StateChangeReason()
            self.state_change_reason = temp_model.from_map(m.get('StateChangeReason'))

        if m.get('StatusSummary') is not None:
            self.status_summary = m.get('StatusSummary')

        if m.get('SupportActions') is not None:
            self.support_actions = m.get('SupportActions')

        if m.get('TargetResourceIds') is not None:
            self.target_resource_ids = m.get('TargetResourceIds')

        if m.get('TargetResourceType') is not None:
            self.target_resource_type = m.get('TargetResourceType')

        return self

