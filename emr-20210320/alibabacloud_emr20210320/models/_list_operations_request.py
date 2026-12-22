# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_emr20210320 import models as main_models
from darabonba.model import DaraModel

class ListOperationsRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        end_time: int = None,
        max_results: int = None,
        next_token: str = None,
        operate_user_id: str = None,
        operation_ids: List[str] = None,
        operation_state: str = None,
        operation_states: List[str] = None,
        operation_type: str = None,
        parent_activity_id: str = None,
        region_id: str = None,
        start_time: int = None,
        status_summary: str = None,
        tags: List[main_models.Tag] = None,
        target_resource_type: str = None,
    ):
        # The cluster ID.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The end time of the query. The value is a UNIX timestamp in milliseconds.
        self.end_time = end_time
        # The maximum number of records to return in a single call. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The token that specifies the start position for the query. Leave this parameter empty to start from the beginning.
        self.next_token = next_token
        # The ID of the operator.
        self.operate_user_id = operate_user_id
        # The list of operation IDs.
        self.operation_ids = operation_ids
        # The operation status. Valid values:
        # - HUMAN_PROCESSING: Pending manual processing.
        # - COMPLETED: Completed.
        # - FAILED: Failed.
        # - IN_PROGRESS: In progress.
        # - RUNNING: Running.
        # - TERMINATED: Terminated.
        self.operation_state = operation_state
        # The list of operation statuses.
        self.operation_states = operation_states
        # The operation type. Valid values:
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
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The start time of the query. The value is a UNIX timestamp in milliseconds.
        self.start_time = start_time
        # The additional information about the activity status. For example, if a failed task exists, the value is EXIST_FAILED_TASK.
        self.status_summary = status_summary
        # The list of tags.
        self.tags = tags
        # The target resource type.
        self.target_resource_type = target_resource_type

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.operate_user_id is not None:
            result['OperateUserId'] = self.operate_user_id

        if self.operation_ids is not None:
            result['OperationIds'] = self.operation_ids

        if self.operation_state is not None:
            result['OperationState'] = self.operation_state

        if self.operation_states is not None:
            result['OperationStates'] = self.operation_states

        if self.operation_type is not None:
            result['OperationType'] = self.operation_type

        if self.parent_activity_id is not None:
            result['ParentActivityId'] = self.parent_activity_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        if self.status_summary is not None:
            result['StatusSummary'] = self.status_summary

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        if self.target_resource_type is not None:
            result['TargetResourceType'] = self.target_resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OperateUserId') is not None:
            self.operate_user_id = m.get('OperateUserId')

        if m.get('OperationIds') is not None:
            self.operation_ids = m.get('OperationIds')

        if m.get('OperationState') is not None:
            self.operation_state = m.get('OperationState')

        if m.get('OperationStates') is not None:
            self.operation_states = m.get('OperationStates')

        if m.get('OperationType') is not None:
            self.operation_type = m.get('OperationType')

        if m.get('ParentActivityId') is not None:
            self.parent_activity_id = m.get('ParentActivityId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        if m.get('StatusSummary') is not None:
            self.status_summary = m.get('StatusSummary')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.Tag()
                self.tags.append(temp_model.from_map(k1))

        if m.get('TargetResourceType') is not None:
            self.target_resource_type = m.get('TargetResourceType')

        return self

