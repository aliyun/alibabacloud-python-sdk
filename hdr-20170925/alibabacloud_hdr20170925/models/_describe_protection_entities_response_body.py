# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeProtectionEntitiesResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        page_number: int = None,
        page_size: int = None,
        protection_entities: main_models.DescribeProtectionEntitiesResponseBodyProtectionEntities = None,
        request_id: str = None,
        success: bool = None,
        total_count: int = None,
    ):
        # The error code or status code corresponding to the event. For ALARM events, this is the HDR business error code. For other event types, this field may be empty.
        self.code = code
        # The returned message. The value is successful if the call succeeds, or an error description if the call fails.
        self.message = message
        # The current page number for paging in the paged query. Default value: 1.
        self.page_number = page_number
        # The paging Settings for the number of entries per page in the paged query. Default value: 10.
        self.page_size = page_size
        # The protection instances.
        self.protection_entities = protection_entities
        # The request ID. This ID is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # Indicates whether the call was successful. If the value is false, the gateway maps the response to an API error based on the Code and Message fields.
        self.success = success
        # The total number of records that meet the query conditions.
        self.total_count = total_count

    def validate(self):
        if self.protection_entities:
            self.protection_entities.validate()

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

        if self.protection_entities is not None:
            result['ProtectionEntities'] = self.protection_entities.to_map()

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

        if m.get('ProtectionEntities') is not None:
            temp_model = main_models.DescribeProtectionEntitiesResponseBodyProtectionEntities()
            self.protection_entities = temp_model.from_map(m.get('ProtectionEntities'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeProtectionEntitiesResponseBodyProtectionEntities(DaraModel):
    def __init__(
        self,
        protection_entity: List[main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntity] = None,
    ):
        # The list of protection instances.
        self.protection_entity = protection_entity

    def validate(self):
        if self.protection_entity:
            for v1 in self.protection_entity:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ProtectionEntity'] = []
        if self.protection_entity is not None:
            for k1 in self.protection_entity:
                result['ProtectionEntity'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.protection_entity = []
        if m.get('ProtectionEntity') is not None:
            for k1 in m.get('ProtectionEntity'):
                temp_model = main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntity()
                self.protection_entity.append(temp_model.from_map(k1))

        return self

class DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntity(DaraModel):
    def __init__(
        self,
        actual_rpo: int = None,
        allow_actions: List[str] = None,
        cdr_extend_dto: main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityCdrExtendDTO = None,
        deletion_protection: bool = None,
        direction: str = None,
        disk_count: int = None,
        disk_size: int = None,
        dr_charge_type: str = None,
        dr_instance_id: str = None,
        dr_instance_name: str = None,
        drill_instance_id: str = None,
        drill_instance_name: str = None,
        drill_status: str = None,
        entity_id: str = None,
        errno: str = None,
        events: List[main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityEvents] = None,
        expect_rpo: int = None,
        failover_strategy: main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityFailoverStrategy = None,
        full_sync_current_size: int = None,
        full_sync_progress: int = None,
        full_sync_start_time: int = None,
        full_sync_total_size: int = None,
        group_id: str = None,
        product_charge_type: str = None,
        product_instance_id: str = None,
        product_instance_name: str = None,
        protection_instance_id: str = None,
        recovered_instance_id: str = None,
        recovered_instance_name: str = None,
        replication_health: str = None,
        replication_instance_id: str = None,
        replication_instance_name: str = None,
        replication_strategy: main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityReplicationStrategy = None,
        site_pair_id: str = None,
        source_instance_id: str = None,
        source_instance_name: str = None,
        start_protect_timestamp: str = None,
        status: str = None,
        target_instance_id: str = None,
        target_instance_name: str = None,
        task_id: str = None,
        test_recovered_instance_id: str = None,
        test_recovered_instance_name: str = None,
        type: str = None,
    ):
        # The actual RPO, in seconds.
        self.actual_rpo = actual_rpo
        # The list of operations that can be executed on the protection instance. This list is determined by the protection instance status and the drill status. The values are the enumeration names of ProtectionInstanceAction. Common values include enableReplication (start replication), disableReplication (stop replication), testFailover (drill switch), testCleanup (drill cleanup), forcedFailover (forced fault switch), commitFailover (commit fault switch), failback (fault switchback), commitFailback (commit fault switchback), changeRecoveryPoint (change recovery point), reversedEnableReplication (start reverse replication), restart (restart), and unregister (unregister). An empty array is returned if no operations can be executed.
        self.allow_actions = allow_actions
        # The extended information for continuous replication disaster recovery (hdr_cdp). This field is empty for cloud disk asynchronous replication (hdr_ebs).
        self.cdr_extend_dto = cdr_extend_dto
        # Indicates whether release protection is enabled for the production instance. Valid values:
        # - true: Release protection is enabled. The protection instance cannot be removed from the protection group.
        # - false: Release protection is disabled.
        self.deletion_protection = deletion_protection
        # The current replication direction. Valid values:
        # - FORWARD: Forward replication from the production site to the disaster recovery site.
        # - REVERSED: Reverse replication from the disaster recovery site to the production site.
        self.direction = direction
        # The number of protected cloud disks.
        self.disk_count = disk_count
        # The total capacity of the protected cloud disks, in GB.
        self.disk_size = disk_size
        # The billing type of the disaster recovery site.
        self.dr_charge_type = dr_charge_type
        # The ECS instance ID at the disaster recovery site.
        self.dr_instance_id = dr_instance_id
        # The name of the ECS instance at the disaster recovery site.
        self.dr_instance_name = dr_instance_name
        # The drill ECS instance ID at the disaster recovery site.
        self.drill_instance_id = drill_instance_id
        # The name of the drill ECS instance at the disaster recovery site.
        self.drill_instance_name = drill_instance_name
        # The drill ECS instance status. Valid values:
        # - testFailovering: Drill switch in progress.
        # - testFailovered: Drill switch completed.
        # - testFailoverError: Drill switch failed.
        # - testCleanuping: Drill cleanup in progress.
        # - testCleanupError: Drill cleanup failed.
        # This field is empty if no drill has been performed.
        self.drill_status = drill_status
        # **[Deprecated]** Use ProtectionInstanceId instead.
        self.entity_id = entity_id
        # The error code. This field is returned when the protection instance is in an abnormal state and is used to locate faults in the replication task.
        self.errno = errno
        # The list of events for the protection instance, which records recent alerts and configuration change events for the instance. An empty array is returned if no events exist.
        self.events = events
        # The expected recovery point objective (RPO), in seconds.
        self.expect_rpo = expect_rpo
        # The recovery policy. This field is returned only for continuous replication disaster recovery (hdr_cdp) and is empty for cloud disk asynchronous replication (hdr_ebs).
        self.failover_strategy = failover_strategy
        # The size of replicated data, in bytes.
        self.full_sync_current_size = full_sync_current_size
        # The progress of full replication, as an integer percentage ranging from 0 to 100. This field is returned only when the instance is in the full replication state.
        self.full_sync_progress = full_sync_progress
        # The start time of full replication. The value is a UNIX timestamp in seconds (UTC). This field is returned only when the instance is in the full replication state.
        self.full_sync_start_time = full_sync_start_time
        # The total size of full replication, in bytes.
        self.full_sync_total_size = full_sync_total_size
        # The protection group ID used to filter the results.
        self.group_id = group_id
        # The billing type of the production site.
        self.product_charge_type = product_charge_type
        # The ECS instance ID at the production site, which is the protected instance.
        self.product_instance_id = product_instance_id
        # The name of the ECS instance at the production site.
        self.product_instance_name = product_instance_name
        # The protection instance ID used to filter the results. If this parameter is specified and no results are found, the ProtectionInstanceNotExist error code is returned.
        self.protection_instance_id = protection_instance_id
        # **[Deprecated]** Use DrInstanceId instead.
        self.recovered_instance_id = recovered_instance_id
        # **[Deprecated]** Use DrInstanceName instead.
        self.recovered_instance_name = recovered_instance_name
        # The replication health status. Valid values:
        # - healthy: Normal.
        self.replication_health = replication_health
        # The replication instance ID at the disaster recovery site. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.replication_instance_id = replication_instance_id
        # The name of the replication instance at the disaster recovery site. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.replication_instance_name = replication_instance_name
        # The replication policy. This field is returned only for continuous replication disaster recovery (hdr_cdp) and is empty for cloud disk asynchronous replication (hdr_ebs).
        self.replication_strategy = replication_strategy
        # The ID of the site pair.
        self.site_pair_id = site_pair_id
        # **[Deprecated]** Use ProductInstanceId instead.
        self.source_instance_id = source_instance_id
        # **[Deprecated]** Use ProductInstanceName instead.
        self.source_instance_name = source_instance_name
        # The time when protection was enabled. The value is a UNIX timestamp in seconds (UTC).
        self.start_protect_timestamp = start_protect_timestamp
        # The protection instance status. Valid values:
        # - preparing: Preparing.
        # - agentInstalling: Installing the agent.
        # - agentInstalled: Agent installed.
        # - agentInstallError: Agent installation failed.
        # - registering: Registering.
        # - registered: Registered.
        # - registerError: Registration failed.
        # - initialized: Initialized.
        # - enableReplicating: Starting replication.
        # - enableReplicatingError: Failed to start replication.
        # - initialFullSync: Performing full replication.
        # - replicating: Performing incremental replication.
        # - replicatingError: Replication fault.
        # - disableReplicating: Stopping replication.
        # - disableReplicatingError: Failed to stop replication.
        # - failovering: Fault switch in progress.
        # - failovered: Fault switch completed.
        # - failoverError: Fault switch failed.
        # - committing: Committing.
        # - committed: Committed.
        # - commitError: Commit failed.
        # - failbackCommitting: Committing fault switchback.
        # - failbackCommitError: Fault switchback commit failed.
        # - reversedRegistering: Performing reverse registration.
        # - reversedRegistered: Reverse registration completed.
        # - reversedRegisterError: Reverse registration failed.
        # - reversedInitialized: Reverse initialization completed.
        # - reversedEnableReplicating: Starting reverse replication.
        # - reversedEnableReplicatingError: Failed to start reverse replication.
        # - reversedInitialFullSync: Performing reverse full replication.
        # - reversedReplicating: Performing reverse incremental replication.
        # - reversedReplicatingError: Reverse replication fault.
        # - reversedDisableReplicating: Stopping reverse replication.
        # - reversedDisableReplicatingError: Failed to stop reverse replication.
        # - failbacking: Performing fault switchback.
        # - failbacked: Fault switchback completed.
        # - failbackError: Fault switchback failed.
        # - unregistering: Unregistering.
        # - unregisterError: Unregistration failed.
        # - repairReplicating: Repairing replication.
        # - repairReplicatingError: Replication repair failed.
        self.status = status
        # The recovery instance ID at the disaster recovery site. This field is returned only for continuous replication disaster recovery (hdr_cdp) and is empty for cloud disk asynchronous replication (hdr_ebs).
        self.target_instance_id = target_instance_id
        # The name of the recovery instance at the disaster recovery site. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.target_instance_name = target_instance_name
        # The ID of the task that is currently being executed on the protection instance. This field is empty if no task is being executed.
        self.task_id = task_id
        # **[Deprecated]** Use DrillInstanceId instead.
        self.test_recovered_instance_id = test_recovered_instance_id
        # **[Deprecated]** Use DrillInstanceName instead.
        self.test_recovered_instance_name = test_recovered_instance_name
        # The instance protection type. This field is not used in the current version and the returned value has no business meaning.
        self.type = type

    def validate(self):
        if self.cdr_extend_dto:
            self.cdr_extend_dto.validate()
        if self.events:
            for v1 in self.events:
                 if v1:
                    v1.validate()
        if self.failover_strategy:
            self.failover_strategy.validate()
        if self.replication_strategy:
            self.replication_strategy.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual_rpo is not None:
            result['ActualRpo'] = self.actual_rpo

        if self.allow_actions is not None:
            result['AllowActions'] = self.allow_actions

        if self.cdr_extend_dto is not None:
            result['CdrExtendDTO'] = self.cdr_extend_dto.to_map()

        if self.deletion_protection is not None:
            result['DeletionProtection'] = self.deletion_protection

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.disk_count is not None:
            result['DiskCount'] = self.disk_count

        if self.disk_size is not None:
            result['DiskSize'] = self.disk_size

        if self.dr_charge_type is not None:
            result['DrChargeType'] = self.dr_charge_type

        if self.dr_instance_id is not None:
            result['DrInstanceId'] = self.dr_instance_id

        if self.dr_instance_name is not None:
            result['DrInstanceName'] = self.dr_instance_name

        if self.drill_instance_id is not None:
            result['DrillInstanceId'] = self.drill_instance_id

        if self.drill_instance_name is not None:
            result['DrillInstanceName'] = self.drill_instance_name

        if self.drill_status is not None:
            result['DrillStatus'] = self.drill_status

        if self.entity_id is not None:
            result['EntityId'] = self.entity_id

        if self.errno is not None:
            result['Errno'] = self.errno

        result['Events'] = []
        if self.events is not None:
            for k1 in self.events:
                result['Events'].append(k1.to_map() if k1 else None)

        if self.expect_rpo is not None:
            result['ExpectRpo'] = self.expect_rpo

        if self.failover_strategy is not None:
            result['FailoverStrategy'] = self.failover_strategy.to_map()

        if self.full_sync_current_size is not None:
            result['FullSyncCurrentSize'] = self.full_sync_current_size

        if self.full_sync_progress is not None:
            result['FullSyncProgress'] = self.full_sync_progress

        if self.full_sync_start_time is not None:
            result['FullSyncStartTime'] = self.full_sync_start_time

        if self.full_sync_total_size is not None:
            result['FullSyncTotalSize'] = self.full_sync_total_size

        if self.group_id is not None:
            result['GroupId'] = self.group_id

        if self.product_charge_type is not None:
            result['ProductChargeType'] = self.product_charge_type

        if self.product_instance_id is not None:
            result['ProductInstanceId'] = self.product_instance_id

        if self.product_instance_name is not None:
            result['ProductInstanceName'] = self.product_instance_name

        if self.protection_instance_id is not None:
            result['ProtectionInstanceId'] = self.protection_instance_id

        if self.recovered_instance_id is not None:
            result['RecoveredInstanceId'] = self.recovered_instance_id

        if self.recovered_instance_name is not None:
            result['RecoveredInstanceName'] = self.recovered_instance_name

        if self.replication_health is not None:
            result['ReplicationHealth'] = self.replication_health

        if self.replication_instance_id is not None:
            result['ReplicationInstanceId'] = self.replication_instance_id

        if self.replication_instance_name is not None:
            result['ReplicationInstanceName'] = self.replication_instance_name

        if self.replication_strategy is not None:
            result['ReplicationStrategy'] = self.replication_strategy.to_map()

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.source_instance_id is not None:
            result['SourceInstanceId'] = self.source_instance_id

        if self.source_instance_name is not None:
            result['SourceInstanceName'] = self.source_instance_name

        if self.start_protect_timestamp is not None:
            result['StartProtectTimestamp'] = self.start_protect_timestamp

        if self.status is not None:
            result['Status'] = self.status

        if self.target_instance_id is not None:
            result['TargetInstanceId'] = self.target_instance_id

        if self.target_instance_name is not None:
            result['TargetInstanceName'] = self.target_instance_name

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.test_recovered_instance_id is not None:
            result['TestRecoveredInstanceId'] = self.test_recovered_instance_id

        if self.test_recovered_instance_name is not None:
            result['TestRecoveredInstanceName'] = self.test_recovered_instance_name

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActualRpo') is not None:
            self.actual_rpo = m.get('ActualRpo')

        if m.get('AllowActions') is not None:
            self.allow_actions = m.get('AllowActions')

        if m.get('CdrExtendDTO') is not None:
            temp_model = main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityCdrExtendDTO()
            self.cdr_extend_dto = temp_model.from_map(m.get('CdrExtendDTO'))

        if m.get('DeletionProtection') is not None:
            self.deletion_protection = m.get('DeletionProtection')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('DiskCount') is not None:
            self.disk_count = m.get('DiskCount')

        if m.get('DiskSize') is not None:
            self.disk_size = m.get('DiskSize')

        if m.get('DrChargeType') is not None:
            self.dr_charge_type = m.get('DrChargeType')

        if m.get('DrInstanceId') is not None:
            self.dr_instance_id = m.get('DrInstanceId')

        if m.get('DrInstanceName') is not None:
            self.dr_instance_name = m.get('DrInstanceName')

        if m.get('DrillInstanceId') is not None:
            self.drill_instance_id = m.get('DrillInstanceId')

        if m.get('DrillInstanceName') is not None:
            self.drill_instance_name = m.get('DrillInstanceName')

        if m.get('DrillStatus') is not None:
            self.drill_status = m.get('DrillStatus')

        if m.get('EntityId') is not None:
            self.entity_id = m.get('EntityId')

        if m.get('Errno') is not None:
            self.errno = m.get('Errno')

        self.events = []
        if m.get('Events') is not None:
            for k1 in m.get('Events'):
                temp_model = main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityEvents()
                self.events.append(temp_model.from_map(k1))

        if m.get('ExpectRpo') is not None:
            self.expect_rpo = m.get('ExpectRpo')

        if m.get('FailoverStrategy') is not None:
            temp_model = main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityFailoverStrategy()
            self.failover_strategy = temp_model.from_map(m.get('FailoverStrategy'))

        if m.get('FullSyncCurrentSize') is not None:
            self.full_sync_current_size = m.get('FullSyncCurrentSize')

        if m.get('FullSyncProgress') is not None:
            self.full_sync_progress = m.get('FullSyncProgress')

        if m.get('FullSyncStartTime') is not None:
            self.full_sync_start_time = m.get('FullSyncStartTime')

        if m.get('FullSyncTotalSize') is not None:
            self.full_sync_total_size = m.get('FullSyncTotalSize')

        if m.get('GroupId') is not None:
            self.group_id = m.get('GroupId')

        if m.get('ProductChargeType') is not None:
            self.product_charge_type = m.get('ProductChargeType')

        if m.get('ProductInstanceId') is not None:
            self.product_instance_id = m.get('ProductInstanceId')

        if m.get('ProductInstanceName') is not None:
            self.product_instance_name = m.get('ProductInstanceName')

        if m.get('ProtectionInstanceId') is not None:
            self.protection_instance_id = m.get('ProtectionInstanceId')

        if m.get('RecoveredInstanceId') is not None:
            self.recovered_instance_id = m.get('RecoveredInstanceId')

        if m.get('RecoveredInstanceName') is not None:
            self.recovered_instance_name = m.get('RecoveredInstanceName')

        if m.get('ReplicationHealth') is not None:
            self.replication_health = m.get('ReplicationHealth')

        if m.get('ReplicationInstanceId') is not None:
            self.replication_instance_id = m.get('ReplicationInstanceId')

        if m.get('ReplicationInstanceName') is not None:
            self.replication_instance_name = m.get('ReplicationInstanceName')

        if m.get('ReplicationStrategy') is not None:
            temp_model = main_models.DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityReplicationStrategy()
            self.replication_strategy = temp_model.from_map(m.get('ReplicationStrategy'))

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('SourceInstanceId') is not None:
            self.source_instance_id = m.get('SourceInstanceId')

        if m.get('SourceInstanceName') is not None:
            self.source_instance_name = m.get('SourceInstanceName')

        if m.get('StartProtectTimestamp') is not None:
            self.start_protect_timestamp = m.get('StartProtectTimestamp')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TargetInstanceId') is not None:
            self.target_instance_id = m.get('TargetInstanceId')

        if m.get('TargetInstanceName') is not None:
            self.target_instance_name = m.get('TargetInstanceName')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TestRecoveredInstanceId') is not None:
            self.test_recovered_instance_id = m.get('TestRecoveredInstanceId')

        if m.get('TestRecoveredInstanceName') is not None:
            self.test_recovered_instance_name = m.get('TestRecoveredInstanceName')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityReplicationStrategy(DaraModel):
    def __init__(
        self,
        app_consistency_policy: str = None,
        consistent_type: str = None,
        crash_consistency_policy: str = None,
    ):
        # The application consistency policy. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.app_consistency_policy = app_consistency_policy
        # The consistency type. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.consistent_type = consistent_type
        # The crash consistency policy. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.crash_consistency_policy = crash_consistency_policy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_consistency_policy is not None:
            result['AppConsistencyPolicy'] = self.app_consistency_policy

        if self.consistent_type is not None:
            result['ConsistentType'] = self.consistent_type

        if self.crash_consistency_policy is not None:
            result['CrashConsistencyPolicy'] = self.crash_consistency_policy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppConsistencyPolicy') is not None:
            self.app_consistency_policy = m.get('AppConsistencyPolicy')

        if m.get('ConsistentType') is not None:
            self.consistent_type = m.get('ConsistentType')

        if m.get('CrashConsistencyPolicy') is not None:
            self.crash_consistency_policy = m.get('CrashConsistencyPolicy')

        return self

class DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityFailoverStrategy(DaraModel):
    def __init__(
        self,
        user_data: str = None,
    ):
        # The custom user data of the ECS instance at the disaster recovery site, which must be Base64-encoded. This field is returned only for continuous replication disaster recovery (hdr_cdp).
        self.user_data = user_data

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.user_data is not None:
            result['UserData'] = self.user_data

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UserData') is not None:
            self.user_data = m.get('UserData')

        return self

class DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityEvents(DaraModel):
    def __init__(
        self,
        code: str = None,
        event_type: str = None,
        level: str = None,
        param: str = None,
        relation_id: str = None,
    ):
        # The error code or status code corresponding to the event. For ALARM events, this is the HDR business error code. For other event types, this field may be empty.
        self.code = code
        # The event type. Valid values:
        # - ALARM: Alert event.
        # - SET_IMAGE_ID: Set recovery image.
        # - SET_INSTANCE_TYPE: Set recovery instance type.
        # - RECEIVE_META_DATA: Receive instance metadata.
        # - SET_USER_AKSK: Set access credentials.
        self.event_type = event_type
        # The event level. Valid values:
        # - CRITICAL: Critical.
        # - WARNING: Warning.
        # - INFO: Information.
        self.level = level
        # The event detail parameters in JSON string format. The content varies depending on the event type.
        self.param = param
        # The ID of the resource associated with the event. The target resource varies depending on the event type.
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

class DescribeProtectionEntitiesResponseBodyProtectionEntitiesProtectionEntityCdrExtendDTO(DaraModel):
    def __init__(
        self,
        protection_instance_id: str = None,
        recovery_cpu: int = None,
        recovery_disk_category: str = None,
        recovery_eip_address_id: str = None,
        recovery_instance_name: str = None,
        recovery_instance_type: str = None,
        recovery_memory: int = None,
        recovery_point_id: str = None,
        recovery_point_time: int = None,
        recovery_post_script_content: str = None,
        recovery_post_script_type: str = None,
        recovery_storage_set_id: str = None,
        recovery_storage_set_partition_number: int = None,
        replication_use_original_instance: bool = None,
    ):
        # The protection instance ID used to filter the results. If this parameter is specified and no results are found, the ProtectionInstanceNotExist error code is returned.
        self.protection_instance_id = protection_instance_id
        # The number of vCPUs of the ECS instance at the disaster recovery site.
        self.recovery_cpu = recovery_cpu
        # The cloud disk category of the ECS instance at the disaster recovery site. Valid values: cloud, cloud_efficiency, cloud_ssd, cloud_pperf, cloud_sperf, cloud_essd, local_ssd_pro, local_hdd_pro, ephemeral, and ephemeral_ssd.
        self.recovery_disk_category = recovery_disk_category
        # The elastic IP address (EIP) instance ID attached to the ECS instance at the disaster recovery site. This field is empty if no EIP is specified.
        self.recovery_eip_address_id = recovery_eip_address_id
        # The name of the ECS instance at the disaster recovery site.
        self.recovery_instance_name = recovery_instance_name
        # The instance type of the ECS instance at the disaster recovery site.
        self.recovery_instance_type = recovery_instance_type
        # The memory size of the ECS instance at the disaster recovery site, in MB.
        self.recovery_memory = recovery_memory
        # The ID of the recovery point.
        self.recovery_point_id = recovery_point_id
        # The time of the recovery point. The value is a UNIX timestamp in seconds (UTC).
        self.recovery_point_time = recovery_point_time
        # The content of the script to execute after recovery. This field is empty if the script type is NONE.
        self.recovery_post_script_content = recovery_post_script_content
        # The type of script to execute after the ECS instance at the disaster recovery site is recovered. Valid values:
        # - NONE: No script is executed.
        # - BAT: Windows batch script.
        # - POWERSHELL: PowerShell script.
        # - SHELL: Shell script.
        self.recovery_post_script_type = recovery_post_script_type
        # The ID of the storage set at the disaster recovery site.
        self.recovery_storage_set_id = recovery_storage_set_id
        # The number of partitions in the storage set at the disaster recovery site.
        self.recovery_storage_set_partition_number = recovery_storage_set_partition_number
        # Specifies whether to reuse the original ECS instance at the production site for replication. Valid values:
        # - true: Reuses the original instance.
        # - false: Creates a new disaster recovery instance.
        self.replication_use_original_instance = replication_use_original_instance

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.protection_instance_id is not None:
            result['ProtectionInstanceId'] = self.protection_instance_id

        if self.recovery_cpu is not None:
            result['RecoveryCpu'] = self.recovery_cpu

        if self.recovery_disk_category is not None:
            result['RecoveryDiskCategory'] = self.recovery_disk_category

        if self.recovery_eip_address_id is not None:
            result['RecoveryEipAddressId'] = self.recovery_eip_address_id

        if self.recovery_instance_name is not None:
            result['RecoveryInstanceName'] = self.recovery_instance_name

        if self.recovery_instance_type is not None:
            result['RecoveryInstanceType'] = self.recovery_instance_type

        if self.recovery_memory is not None:
            result['RecoveryMemory'] = self.recovery_memory

        if self.recovery_point_id is not None:
            result['RecoveryPointId'] = self.recovery_point_id

        if self.recovery_point_time is not None:
            result['RecoveryPointTime'] = self.recovery_point_time

        if self.recovery_post_script_content is not None:
            result['RecoveryPostScriptContent'] = self.recovery_post_script_content

        if self.recovery_post_script_type is not None:
            result['RecoveryPostScriptType'] = self.recovery_post_script_type

        if self.recovery_storage_set_id is not None:
            result['RecoveryStorageSetId'] = self.recovery_storage_set_id

        if self.recovery_storage_set_partition_number is not None:
            result['RecoveryStorageSetPartitionNumber'] = self.recovery_storage_set_partition_number

        if self.replication_use_original_instance is not None:
            result['ReplicationUseOriginalInstance'] = self.replication_use_original_instance

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ProtectionInstanceId') is not None:
            self.protection_instance_id = m.get('ProtectionInstanceId')

        if m.get('RecoveryCpu') is not None:
            self.recovery_cpu = m.get('RecoveryCpu')

        if m.get('RecoveryDiskCategory') is not None:
            self.recovery_disk_category = m.get('RecoveryDiskCategory')

        if m.get('RecoveryEipAddressId') is not None:
            self.recovery_eip_address_id = m.get('RecoveryEipAddressId')

        if m.get('RecoveryInstanceName') is not None:
            self.recovery_instance_name = m.get('RecoveryInstanceName')

        if m.get('RecoveryInstanceType') is not None:
            self.recovery_instance_type = m.get('RecoveryInstanceType')

        if m.get('RecoveryMemory') is not None:
            self.recovery_memory = m.get('RecoveryMemory')

        if m.get('RecoveryPointId') is not None:
            self.recovery_point_id = m.get('RecoveryPointId')

        if m.get('RecoveryPointTime') is not None:
            self.recovery_point_time = m.get('RecoveryPointTime')

        if m.get('RecoveryPostScriptContent') is not None:
            self.recovery_post_script_content = m.get('RecoveryPostScriptContent')

        if m.get('RecoveryPostScriptType') is not None:
            self.recovery_post_script_type = m.get('RecoveryPostScriptType')

        if m.get('RecoveryStorageSetId') is not None:
            self.recovery_storage_set_id = m.get('RecoveryStorageSetId')

        if m.get('RecoveryStorageSetPartitionNumber') is not None:
            self.recovery_storage_set_partition_number = m.get('RecoveryStorageSetPartitionNumber')

        if m.get('ReplicationUseOriginalInstance') is not None:
            self.replication_use_original_instance = m.get('ReplicationUseOriginalInstance')

        return self

