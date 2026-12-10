# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDBClusterAndNodesParametersRequest(DaraModel):
    def __init__(
        self,
        clear_binlog: bool = None,
        client_token: str = None,
        dbcluster_id: str = None,
        dbnode_ids: str = None,
        dry_run: bool = None,
        from_time_service: bool = None,
        owner_account: str = None,
        owner_id: int = None,
        parameter_group_id: str = None,
        parameters: str = None,
        planned_end_time: str = None,
        planned_start_time: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        standby_cluster_id_list_need_to_sync: str = None,
    ):
        # Specifies whether to clear binlogs. This parameter takes effect only when binlogs are disabled.
        self.clear_binlog = clear_binlog
        # The client token that is used to ensure the idempotence of the request. You can use the client to generate the token, but you must make sure that the token is unique among different requests. The token can contain only ASCII characters and cannot exceed 64 characters in length.
        self.client_token = client_token
        # The cluster ID. The DBClusterStatus of the target cluster must be Running. You can call the DescribeDBClusters operation to check the current status. Prerequisite: The DBClusterStatus of the cluster must be Running. You can call the DescribeDBClusters operation to verify the status.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # The node IDs. You can set this parameter to modify the cluster parameters and the parameters of specified nodes. Separate multiple node IDs with commas (,).
        # 
        # > If this parameter is left empty, only the cluster parameters are modified.
        self.dbnode_ids = dbnode_ids
        # Specifies whether to perform only a dry run. Valid values: true and false (default). If you set this parameter to true, a dry run is performed to check your permissions and whether the request parameters, target cluster, and specified nodes belong to the cluster. If the dry run succeeds, the DryRunOperation error code is returned, and no actual resource changes or tasks are performed. If the dry run fails, a corresponding error code such as InvalidParameters.Format is returned. For example, if DryRun is set to true and the checks succeed, Code=DryRunOperation is returned. If the checks fail, Code=InvalidParameters.Format is returned. A dry run does not cover all quota, dependency, or conflict checks in the actual execution phase. Passing the dry run does not guarantee the success of the subsequent actual execution. If you set this parameter to false, the request is executed normally.
        self.dry_run = dry_run
        # Specifies whether to execute the parameter modification and cluster restart immediately or on a schedule. Valid values:
        # 
        # - **false** (default): Executes the task on a schedule.
        # 
        # - **true**: Executes the task immediately.
        self.from_time_service = from_time_service
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The parameter template ID.
        self.parameter_group_id = parameter_group_id
        # The JSON string of parameters and their values.
        self.parameters = parameters
        # The latest time to start executing the target scheduled task. The format is `YYYY-MM-DDThh:mm:ssZ` (UTC).
        # > * The latest time must be at least 30 minutes later than the start time.
        # > * If `PlannedStartTime` is set but this parameter is not specified, the latest execution time defaults to 30 minutes after the start time. For example, if `PlannedStartTime` is set to `2021-01-14T09:00:00Z` and this parameter is left empty, the task will start no later than `2021-01-14T09:30:00Z`.
        self.planned_end_time = planned_end_time
        # The earliest time to start executing the scheduled task within the target time period. The format is `YYYY-MM-DDThh:mm:ssZ` (UTC).
        # > * The start time must be within the next 24 hours. For example, if the current time is `2021-01-14T09:00:00Z`, the allowed start time ranges from `2021-01-14T09:00:00Z` to `2021-01-15T09:00:00Z`.
        # > * If this parameter is left empty, the task is executed immediately by default.
        self.planned_start_time = planned_start_time
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The list of secondary clusters in the Global Database Network (GDN) that require parameter settings synchronization.
        self.standby_cluster_id_list_need_to_sync = standby_cluster_id_list_need_to_sync

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clear_binlog is not None:
            result['ClearBinlog'] = self.clear_binlog

        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.dbnode_ids is not None:
            result['DBNodeIds'] = self.dbnode_ids

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.from_time_service is not None:
            result['FromTimeService'] = self.from_time_service

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.parameter_group_id is not None:
            result['ParameterGroupId'] = self.parameter_group_id

        if self.parameters is not None:
            result['Parameters'] = self.parameters

        if self.planned_end_time is not None:
            result['PlannedEndTime'] = self.planned_end_time

        if self.planned_start_time is not None:
            result['PlannedStartTime'] = self.planned_start_time

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.standby_cluster_id_list_need_to_sync is not None:
            result['StandbyClusterIdListNeedToSync'] = self.standby_cluster_id_list_need_to_sync

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClearBinlog') is not None:
            self.clear_binlog = m.get('ClearBinlog')

        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('DBNodeIds') is not None:
            self.dbnode_ids = m.get('DBNodeIds')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('FromTimeService') is not None:
            self.from_time_service = m.get('FromTimeService')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ParameterGroupId') is not None:
            self.parameter_group_id = m.get('ParameterGroupId')

        if m.get('Parameters') is not None:
            self.parameters = m.get('Parameters')

        if m.get('PlannedEndTime') is not None:
            self.planned_end_time = m.get('PlannedEndTime')

        if m.get('PlannedStartTime') is not None:
            self.planned_start_time = m.get('PlannedStartTime')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('StandbyClusterIdListNeedToSync') is not None:
            self.standby_cluster_id_list_need_to_sync = m.get('StandbyClusterIdListNeedToSync')

        return self

