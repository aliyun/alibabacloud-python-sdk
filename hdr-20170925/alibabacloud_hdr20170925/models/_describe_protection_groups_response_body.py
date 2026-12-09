# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeProtectionGroupsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        protection_groups: main_models.DescribeProtectionGroupsResponseBodyProtectionGroups = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The return code. A value of 200 indicates success. A numeric string indicates the corresponding error code upon failure.
        self.code = code
        # The returned message. A value of successful indicates success. An error description indicates failure.
        self.message = message
        # The page number of the current page in a paging query. Default value: 1.
        self.page_number = page_number
        # The Settings of the number of entries per page in a paging query. Default value: 10.
        self.page_size = page_size
        # The protection groups.
        self.protection_groups = protection_groups
        # The ID of the request. The ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call was successful. If the value is false, the gateway maps the response to an API error based on the Code and Message parameters.
        self.success = success
        # The total number of records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.protection_groups:
            self.protection_groups.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.protection_groups is not None:
            result['ProtectionGroups'] = self.protection_groups.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ProtectionGroups') is not None:
            temp_model = main_models.DescribeProtectionGroupsResponseBodyProtectionGroups()
            self.protection_groups = temp_model.from_map(m.get('ProtectionGroups'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeProtectionGroupsResponseBodyProtectionGroups(DaraModel):
    def __init__(
        self,
        protection_group: List[main_models.DescribeProtectionGroupsResponseBodyProtectionGroupsProtectionGroup] = None,
    ):
        # The list of protection groups.
        self.protection_group = protection_group

    def validate(self):
        if self.protection_group:
            for v1 in self.protection_group:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ProtectionGroup'] = []
        if self.protection_group is not None:
            for k1 in self.protection_group:
                result['ProtectionGroup'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.protection_group = []
        if m.get('ProtectionGroup') is not None:
            for k1 in m.get('ProtectionGroup'):
                temp_model = main_models.DescribeProtectionGroupsResponseBodyProtectionGroupsProtectionGroup()
                self.protection_group.append(temp_model.from_map(k1))

        return self

class DescribeProtectionGroupsResponseBodyProtectionGroupsProtectionGroup(DaraModel):
    def __init__(
        self,
        allow_actions: List[str] = None,
        create_time: str = None,
        direction: str = None,
        dr_storage_set_id: str = None,
        dr_storage_set_name: str = None,
        drill_group_id: str = None,
        error_code: str = None,
        error_params: str = None,
        events: List[main_models.DescribeProtectionGroupsResponseBodyProtectionGroupsProtectionGroupEvents] = None,
        full_sync_progress: int = None,
        full_sync_remaining_time: int = None,
        full_sync_start_time: int = None,
        group_id: str = None,
        last_rto: int = None,
        latest_recovery_point: int = None,
        name: str = None,
        number_of_entities: int = None,
        primary_zone_id: str = None,
        product_storage_set_id: str = None,
        product_storage_set_name: str = None,
        real_rpo: int = None,
        replica_bandwidth: int = None,
        replication_enabled: bool = None,
        rpo: int = None,
        secondary_zone_id: str = None,
        site_pair_id: str = None,
        status: str = None,
        task_id: str = None,
        total_target_instances: int = None,
    ):
        # The list of active operations that can be executed on the site pair. CreateProtectionGroup is returned only when the site pair has secondary zone mappings, vSwitch mappings, and security group mappings. Otherwise, an empty array is returned.
        self.allow_actions = allow_actions
        # The creation time in ISO 8601 format.
        self.create_time = create_time
        # The current replication direction. Valid values:
        # - FORWARD: Forward replication.
        # - REVERSED: Reverse replication.
        self.direction = direction
        # The ID of the storage set at the production site.
        self.dr_storage_set_id = dr_storage_set_id
        # The name of the storage set at the disaster recovery site.
        self.dr_storage_set_name = dr_storage_set_name
        # The ID of the drill group.
        self.drill_group_id = drill_group_id
        # The error code returned when an exception occurs in the protection group. The error code is an i18n key. Tested values in the production environment include hdr.replicaGroup.ReplicaGroupInInvalidStatus and hdr.replicaGroup.ReplicaGroupNotExist.
        self.error_code = error_code
        # The parameters attached to the error code in JSON string format. These parameters are used to fill placeholders in the error message.
        self.error_params = error_params
        # The list of events for the protection group. The events are stored as JSON strings in the database and deserialized upon output.
        self.events = events
        # The progress of full replication as an integer percentage. Valid values: 0 to 100. This parameter is returned only when the protection group is in the full replication state.
        self.full_sync_progress = full_sync_progress
        # The estimated remaining time for full replication in seconds. Maximum value: 86400. This parameter is returned only when the protection group is in the full replication state.
        self.full_sync_remaining_time = full_sync_remaining_time
        # The start time of full replication. The value is a UNIX timestamp in seconds (UTC). This parameter is returned only when the protection group is in the full replication state.
        self.full_sync_start_time = full_sync_start_time
        # The ID of the protection group.
        self.group_id = group_id
        # The actual recovery time objective (RTO) of the most recent failover or failback in seconds.
        self.last_rto = last_rto
        # The time of the latest recovery point. The value is a UNIX timestamp in seconds (UTC).
        self.latest_recovery_point = latest_recovery_point
        # The name of the protection group. The name must be 2 to 128 characters in length.
        self.name = name
        # The number of production instances added to the protection group.
        self.number_of_entities = number_of_entities
        # The zone ID of the production site.
        self.primary_zone_id = primary_zone_id
        # The ID of the storage set at the production site.
        self.product_storage_set_id = product_storage_set_id
        # The name of the storage set at the production site.
        self.product_storage_set_name = product_storage_set_name
        # The actual current RPO of the protection group in seconds. Minimum value: 5.
        self.real_rpo = real_rpo
        # The maximum replication bandwidth in Mbit/s. Valid values: 80 to 640. The value must be a multiple of 8. Default value: 640.
        self.replica_bandwidth = replica_bandwidth
        # Specifies whether replication is enabled. This parameter is derived from the status of the protection group. Valid values:
        # - false: Replication is not enabled. The protection group is in the initial, addingEntities, addingEntitiesError, removingEntities, or removingEntitiesError state. You can call EnableReplicationForGroup to start replication.
        # - true: Replication is enabled. The protection group is in other states, indicating that the replication relationship is established. This includes states such as starting replication, performing full replication, performing incremental replication, replication error, stopping replication, and states related to failover and reverse replication.
        self.replication_enabled = replication_enabled
        # The expected recovery point objective (RPO) of the protection group in seconds. Valid values: 120 to 604800. Default value in the production environment: 900.
        self.rpo = rpo
        # The zone ID of the disaster recovery site.
        self.secondary_zone_id = secondary_zone_id
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # The status of the protection group. Valid values:
        # - initial: Initializing.
        # - addingEntities: Adding instances.
        # - addingEntitiesError: Failed to add instances.
        # - removingEntities: Removing instances.
        # - removingEntitiesError: Failed to remove instances.
        # - enableReplicating: Starting replication.
        # - enableReplicatingError: Failed to start replication.
        # - disableReplicating: Stopping replication.
        # - disableReplicatingError: Failed to stop replication.
        # - fullReplicating: Performing full replication.
        # - replicating: Performing incremental replication.
        # - replicatingError: Replication error.
        # - failovering: Performing failover.
        # - failoverError: Failover error.
        # - failovered: Failover completed.
        # - committing: Confirming failover.
        # - commitError: Failover confirmation error.
        # - committed: Failover confirmation completed.
        # - reversedRegistering: Performing reverse registration (continuous replication only).
        # - reversedRegistered: Reverse registration completed (continuous replication only).
        # - reversedRegisterError: Reverse registration error (continuous replication only).
        # - reversedFullReplicating: Performing reverse full replication.
        # - reversedReplicatingError: Reverse replication error.
        # - reversedReplicating: Performing reverse incremental replication.
        # - reversedEnableReplicating: Starting reverse replication.
        # - reversedEnableReplicatingError: Failed to start reverse replication.
        # - reversedDisableReplicating: Stopping reverse replication.
        # - reversedDisableReplicatingError: Failed to stop reverse replication.
        # - failbacking: Performing failback.
        # - failbacked: Failback completed.
        # - failbackError: Failback failed.
        self.status = status
        # The ID of the task. This parameter is returned when a task is being executed for the protection group. If no task is being executed, this parameter is empty.
        self.task_id = task_id
        # The total number of target instances created on the disaster recovery side for the protection group.
        self.total_target_instances = total_target_instances

    def validate(self):
        if self.events:
            for v1 in self.events:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_actions is not None:
            result['AllowActions'] = self.allow_actions

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.dr_storage_set_id is not None:
            result['DrStorageSetId'] = self.dr_storage_set_id

        if self.dr_storage_set_name is not None:
            result['DrStorageSetName'] = self.dr_storage_set_name

        if self.drill_group_id is not None:
            result['DrillGroupId'] = self.drill_group_id

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_params is not None:
            result['ErrorParams'] = self.error_params

        result['Events'] = []
        if self.events is not None:
            for k1 in self.events:
                result['Events'].append(k1.to_map() if k1 else None)

        if self.full_sync_progress is not None:
            result['FullSyncProgress'] = self.full_sync_progress

        if self.full_sync_remaining_time is not None:
            result['FullSyncRemainingTime'] = self.full_sync_remaining_time

        if self.full_sync_start_time is not None:
            result['FullSyncStartTime'] = self.full_sync_start_time

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.last_rto is not None:
            result['LastRto'] = self.last_rto

        if self.latest_recovery_point is not None:
            result['LatestRecoveryPoint'] = self.latest_recovery_point

        if self.name is not None:
            result['Name'] = self.name

        if self.number_of_entities is not None:
            result['NumberOfEntities'] = self.number_of_entities

        if self.primary_zone_id is not None:
            result['PrimaryZoneId'] = self.primary_zone_id

        if self.product_storage_set_id is not None:
            result['ProductStorageSetId'] = self.product_storage_set_id

        if self.product_storage_set_name is not None:
            result['ProductStorageSetName'] = self.product_storage_set_name

        if self.real_rpo is not None:
            result['RealRpo'] = self.real_rpo

        if self.replica_bandwidth is not None:
            result['ReplicaBandwidth'] = self.replica_bandwidth

        if self.replication_enabled is not None:
            result['ReplicationEnabled'] = self.replication_enabled

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        if self.secondary_zone_id is not None:
            result['SecondaryZoneId'] = self.secondary_zone_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.status is not None:
            result['Status'] = self.status

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.total_target_instances is not None:
            result['TotalTargetInstances'] = self.total_target_instances

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowActions') is not None:
            self.allow_actions = m.get('AllowActions')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('DrStorageSetId') is not None:
            self.dr_storage_set_id = m.get('DrStorageSetId')

        if m.get('DrStorageSetName') is not None:
            self.dr_storage_set_name = m.get('DrStorageSetName')

        if m.get('DrillGroupId') is not None:
            self.drill_group_id = m.get('DrillGroupId')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorParams') is not None:
            self.error_params = m.get('ErrorParams')

        self.events = []
        if m.get('Events') is not None:
            for k1 in m.get('Events'):
                temp_model = main_models.DescribeProtectionGroupsResponseBodyProtectionGroupsProtectionGroupEvents()
                self.events.append(temp_model.from_map(k1))

        if m.get('FullSyncProgress') is not None:
            self.full_sync_progress = m.get('FullSyncProgress')

        if m.get('FullSyncRemainingTime') is not None:
            self.full_sync_remaining_time = m.get('FullSyncRemainingTime')

        if m.get('FullSyncStartTime') is not None:
            self.full_sync_start_time = m.get('FullSyncStartTime')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('LastRto') is not None:
            self.last_rto = m.get('LastRto')

        if m.get('LatestRecoveryPoint') is not None:
            self.latest_recovery_point = m.get('LatestRecoveryPoint')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NumberOfEntities') is not None:
            self.number_of_entities = m.get('NumberOfEntities')

        if m.get('PrimaryZoneId') is not None:
            self.primary_zone_id = m.get('PrimaryZoneId')

        if m.get('ProductStorageSetId') is not None:
            self.product_storage_set_id = m.get('ProductStorageSetId')

        if m.get('ProductStorageSetName') is not None:
            self.product_storage_set_name = m.get('ProductStorageSetName')

        if m.get('RealRpo') is not None:
            self.real_rpo = m.get('RealRpo')

        if m.get('ReplicaBandwidth') is not None:
            self.replica_bandwidth = m.get('ReplicaBandwidth')

        if m.get('ReplicationEnabled') is not None:
            self.replication_enabled = m.get('ReplicationEnabled')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        if m.get('SecondaryZoneId') is not None:
            self.secondary_zone_id = m.get('SecondaryZoneId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TotalTargetInstances') is not None:
            self.total_target_instances = m.get('TotalTargetInstances')

        return self

class DescribeProtectionGroupsResponseBodyProtectionGroupsProtectionGroupEvents(DaraModel):
    def __init__(
        self,
        code: str = None,
        event_type: str = None,
        level: str = None,
        param: str = None,
        relation_id: str = None,
    ):
        # The return code. A value of 200 indicates success. A numeric string indicates the corresponding error code upon failure.
        self.code = code
        # The event type. Valid values: ALARM, SET_IMAGE_ID, SET_INSTANCE_TYPE, RECEIVE_META_DATA, and SET_USER_AKSK.
        self.event_type = event_type
        # The level of the event. Valid values:
        # - CRITICAL: Critical.
        # - WARNING: Warning.
        # - INFO: Info.
        self.level = level
        # The event detail parameters in JSON string format.
        self.param = param
        # The ID of the associated resource.
        self.relation_id = relation_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.event_type is not None:
            result['EventType'] = self.event_type

        if self.level is not None:
            result['Level'] = self.level

        if self.param is not None:
            result['Param'] = self.param

        if self.relation_id is not None:
            result['RelationId'] = self.relation_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('EventType') is not None:
            self.event_type = m.get('EventType')

        if m.get('Level') is not None:
            self.level = m.get('Level')

        if m.get('Param') is not None:
            self.param = m.get('Param')

        if m.get('RelationId') is not None:
            self.relation_id = m.get('RelationId')

        return self

