# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeServerResponseBody(DaraModel):
    def __init__(
        self,
        agent_port: int = None,
        agent_version: str = None,
        alias: str = None,
        code: str = None,
        connection_status: str = None,
        consistent: bool = None,
        cpu: int = None,
        crash_consistent_point_policy: str = None,
        disks: str = None,
        errno: str = None,
        full_sync_current_size: int = None,
        full_sync_progress: int = None,
        full_sync_start_time: int = None,
        full_sync_total_size: int = None,
        hostname: str = None,
        incremental_sync_start_time: int = None,
        ip_address: str = None,
        latest_recovery_point_time: str = None,
        memory: int = None,
        message: str = None,
        operations: str = None,
        original_instance_id: str = None,
        os_detail: str = None,
        os_type: str = None,
        primary_site_id: str = None,
        recovered_instance_id: str = None,
        recovered_ip_address: str = None,
        recovery_cpu: int = None,
        recovery_essd_performance_level: str = None,
        recovery_instance_name: str = None,
        recovery_instance_type: str = None,
        recovery_ip_address: str = None,
        recovery_memory: int = None,
        recovery_network: str = None,
        recovery_post_script_content: str = None,
        recovery_post_script_type: str = None,
        recovery_reserve_ip: bool = None,
        recovery_use_dhcp: bool = None,
        recovery_use_essd: bool = None,
        recovery_use_ssd: bool = None,
        replication_infrastructure_id: str = None,
        replication_infrastructure_type: str = None,
        replication_network: str = None,
        replication_use_dhcp: bool = None,
        replication_use_essd: bool = None,
        replication_use_original_instance: bool = None,
        replication_use_ssd: bool = None,
        request_id: str = None,
        rpo: int = None,
        secondary_site_id: str = None,
        server_id: str = None,
        source_gateway_version: str = None,
        status: str = None,
        success: bool = None,
        target_gateway_version: str = None,
        task_id: str = None,
        test_failover_status: str = None,
        test_recovered_instance_id: str = None,
        test_recovered_instance_name: str = None,
        test_recovered_ip_address: str = None,
    ):
        # The client agent port.
        self.agent_port = agent_port
        # The client version.
        self.agent_version = agent_version
        # The alias.
        self.alias = alias
        # The status code.
        self.code = code
        # The connection status.
        self.connection_status = connection_status
        # Indicates whether the instance is in a consistent state.
        self.consistent = consistent
        # The number of CPU cores.
        self.cpu = cpu
        # The recovery point policy.
        self.crash_consistent_point_policy = crash_consistent_point_policy
        # The disk list.
        self.disks = disks
        # The error cause.
        self.errno = errno
        # The completed size of full replication, in bytes.
        self.full_sync_current_size = full_sync_current_size
        # The progress percentage of full replication.
        self.full_sync_progress = full_sync_progress
        # The start time of full replication.
        self.full_sync_start_time = full_sync_start_time
        # The total size of full replication, in bytes.
        self.full_sync_total_size = full_sync_total_size
        # The hostname.
        self.hostname = hostname
        # The start time of incremental replication.
        self.incremental_sync_start_time = incremental_sync_start_time
        # The IP address of the protected server.
        self.ip_address = ip_address
        # The time when the latest recovery point was created.
        self.latest_recovery_point_time = latest_recovery_point_time
        # The memory size.
        self.memory = memory
        # The returned message.
        self.message = message
        # The supported operations.
        self.operations = operations
        # The source instance ID.
        self.original_instance_id = original_instance_id
        # The operating system details.
        self.os_detail = os_detail
        # The operating system type.
        self.os_type = os_type
        # The ID of the primary site.
        self.primary_site_id = primary_site_id
        # The ID of the failover instance.
        self.recovered_instance_id = recovered_instance_id
        # The IP address of the failover instance.
        self.recovered_ip_address = recovered_ip_address
        # The number of CPU cores of the failover instance.
        self.recovery_cpu = recovery_cpu
        # The performance level of the ESSD used by the drill or failover instance.
        self.recovery_essd_performance_level = recovery_essd_performance_level
        # The name of the instance used for failover.
        self.recovery_instance_name = recovery_instance_name
        # The instance type used for failover.
        self.recovery_instance_type = recovery_instance_type
        # The manually configured IP address of the failover instance.
        self.recovery_ip_address = recovery_ip_address
        # The memory size of the instance used for failover.
        self.recovery_memory = recovery_memory
        # The vSwitch ID of the failover instance.
        self.recovery_network = recovery_network
        # The content of the script executed after the failover instance is started.
        self.recovery_post_script_content = recovery_post_script_content
        # The type of the script executed after the drill instance is started. Valid value: SHELL.
        self.recovery_post_script_type = recovery_post_script_type
        # Specifies whether the drill instance retains the IP address of the source server. The vSwitch where the drill is performed must contain the corresponding CIDR block.
        self.recovery_reserve_ip = recovery_reserve_ip
        # Specifies whether DHCP is used to automatically assign an IP address during recovery.
        self.recovery_use_dhcp = recovery_use_dhcp
        # Specifies whether ESSDs are used as the cloud disk type for the failover instance.
        self.recovery_use_essd = recovery_use_essd
        # Specifies whether standard SSDs are used as the cloud disk type for the failover instance.
        self.recovery_use_ssd = recovery_use_ssd
        # The infrastructure ID of the destination site.
        self.replication_infrastructure_id = replication_infrastructure_id
        # The infrastructure type used for replication.
        self.replication_infrastructure_type = replication_infrastructure_type
        # The vSwitch ID of the replication network.
        self.replication_network = replication_network
        # Specifies whether DHCP is used for replication.
        self.replication_use_dhcp = replication_use_dhcp
        # Specifies whether ESSDs are used for the shadow instance.
        self.replication_use_essd = replication_use_essd
        # Specifies whether the source server is used for reverse replication.
        self.replication_use_original_instance = replication_use_original_instance
        # Specifies whether standard SSDs are used for the shadow instance.
        self.replication_use_ssd = replication_use_ssd
        # The ID of the request.
        self.request_id = request_id
        # The recovery point objective, in seconds.
        self.rpo = rpo
        # The ID of the secondary site.
        self.secondary_site_id = secondary_site_id
        # The ID of the protected server.
        self.server_id = server_id
        # The gateway version of the primary site.
        self.source_gateway_version = source_gateway_version
        # The instance status.
        self.status = status
        # Indicates whether the request is successful.
        self.success = success
        # The gateway version of the destination.
        self.target_gateway_version = target_gateway_version
        # The task ID.
        self.task_id = task_id
        # The status of disaster recovery drills.
        self.test_failover_status = test_failover_status
        # The ID of the instance used for disaster recovery drills.
        self.test_recovered_instance_id = test_recovered_instance_id
        # The name of the instance used for disaster recovery drills.
        self.test_recovered_instance_name = test_recovered_instance_name
        # The IP address of the instance used for disaster recovery drills.
        self.test_recovered_ip_address = test_recovered_ip_address

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_port is not None:
            result['AgentPort'] = self.agent_port

        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.alias is not None:
            result['Alias'] = self.alias

        if self.code is not None:
            result['Code'] = self.code

        if self.connection_status is not None:
            result['ConnectionStatus'] = self.connection_status

        if self.consistent is not None:
            result['Consistent'] = self.consistent

        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.crash_consistent_point_policy is not None:
            result['CrashConsistentPointPolicy'] = self.crash_consistent_point_policy

        if self.disks is not None:
            result['Disks'] = self.disks

        if self.errno is not None:
            result['Errno'] = self.errno

        if self.full_sync_current_size is not None:
            result['FullSyncCurrentSize'] = self.full_sync_current_size

        if self.full_sync_progress is not None:
            result['FullSyncProgress'] = self.full_sync_progress

        if self.full_sync_start_time is not None:
            result['FullSyncStartTime'] = self.full_sync_start_time

        if self.full_sync_total_size is not None:
            result['FullSyncTotalSize'] = self.full_sync_total_size

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.incremental_sync_start_time is not None:
            result['IncrementalSyncStartTime'] = self.incremental_sync_start_time

        if self.ip_address is not None:
            result['IpAddress'] = self.ip_address

        if self.latest_recovery_point_time is not None:
            result['LatestRecoveryPointTime'] = self.latest_recovery_point_time

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.message is not None:
            result['Message'] = self.message

        if self.operations is not None:
            result['Operations'] = self.operations

        if self.original_instance_id is not None:
            result['OriginalInstanceId'] = self.original_instance_id

        if self.os_detail is not None:
            result['OsDetail'] = self.os_detail

        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.primary_site_id is not None:
            result['PrimarySiteId'] = self.primary_site_id

        if self.recovered_instance_id is not None:
            result['RecoveredInstanceId'] = self.recovered_instance_id

        if self.recovered_ip_address is not None:
            result['RecoveredIpAddress'] = self.recovered_ip_address

        if self.recovery_cpu is not None:
            result['RecoveryCpu'] = self.recovery_cpu

        if self.recovery_essd_performance_level is not None:
            result['RecoveryEssdPerformanceLevel'] = self.recovery_essd_performance_level

        if self.recovery_instance_name is not None:
            result['RecoveryInstanceName'] = self.recovery_instance_name

        if self.recovery_instance_type is not None:
            result['RecoveryInstanceType'] = self.recovery_instance_type

        if self.recovery_ip_address is not None:
            result['RecoveryIpAddress'] = self.recovery_ip_address

        if self.recovery_memory is not None:
            result['RecoveryMemory'] = self.recovery_memory

        if self.recovery_network is not None:
            result['RecoveryNetwork'] = self.recovery_network

        if self.recovery_post_script_content is not None:
            result['RecoveryPostScriptContent'] = self.recovery_post_script_content

        if self.recovery_post_script_type is not None:
            result['RecoveryPostScriptType'] = self.recovery_post_script_type

        if self.recovery_reserve_ip is not None:
            result['RecoveryReserveIp'] = self.recovery_reserve_ip

        if self.recovery_use_dhcp is not None:
            result['RecoveryUseDhcp'] = self.recovery_use_dhcp

        if self.recovery_use_essd is not None:
            result['RecoveryUseEssd'] = self.recovery_use_essd

        if self.recovery_use_ssd is not None:
            result['RecoveryUseSsd'] = self.recovery_use_ssd

        if self.replication_infrastructure_id is not None:
            result['ReplicationInfrastructureId'] = self.replication_infrastructure_id

        if self.replication_infrastructure_type is not None:
            result['ReplicationInfrastructureType'] = self.replication_infrastructure_type

        if self.replication_network is not None:
            result['ReplicationNetwork'] = self.replication_network

        if self.replication_use_dhcp is not None:
            result['ReplicationUseDhcp'] = self.replication_use_dhcp

        if self.replication_use_essd is not None:
            result['ReplicationUseEssd'] = self.replication_use_essd

        if self.replication_use_original_instance is not None:
            result['ReplicationUseOriginalInstance'] = self.replication_use_original_instance

        if self.replication_use_ssd is not None:
            result['ReplicationUseSsd'] = self.replication_use_ssd

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.rpo is not None:
            result['Rpo'] = self.rpo

        if self.secondary_site_id is not None:
            result['SecondarySiteId'] = self.secondary_site_id

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.source_gateway_version is not None:
            result['SourceGatewayVersion'] = self.source_gateway_version

        if self.status is not None:
            result['Status'] = self.status

        if self.success is not None:
            result['Success'] = self.success

        if self.target_gateway_version is not None:
            result['TargetGatewayVersion'] = self.target_gateway_version

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        if self.test_failover_status is not None:
            result['TestFailoverStatus'] = self.test_failover_status

        if self.test_recovered_instance_id is not None:
            result['TestRecoveredInstanceId'] = self.test_recovered_instance_id

        if self.test_recovered_instance_name is not None:
            result['TestRecoveredInstanceName'] = self.test_recovered_instance_name

        if self.test_recovered_ip_address is not None:
            result['TestRecoveredIpAddress'] = self.test_recovered_ip_address

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentPort') is not None:
            self.agent_port = m.get('AgentPort')

        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('Alias') is not None:
            self.alias = m.get('Alias')

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ConnectionStatus') is not None:
            self.connection_status = m.get('ConnectionStatus')

        if m.get('Consistent') is not None:
            self.consistent = m.get('Consistent')

        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('CrashConsistentPointPolicy') is not None:
            self.crash_consistent_point_policy = m.get('CrashConsistentPointPolicy')

        if m.get('Disks') is not None:
            self.disks = m.get('Disks')

        if m.get('Errno') is not None:
            self.errno = m.get('Errno')

        if m.get('FullSyncCurrentSize') is not None:
            self.full_sync_current_size = m.get('FullSyncCurrentSize')

        if m.get('FullSyncProgress') is not None:
            self.full_sync_progress = m.get('FullSyncProgress')

        if m.get('FullSyncStartTime') is not None:
            self.full_sync_start_time = m.get('FullSyncStartTime')

        if m.get('FullSyncTotalSize') is not None:
            self.full_sync_total_size = m.get('FullSyncTotalSize')

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('IncrementalSyncStartTime') is not None:
            self.incremental_sync_start_time = m.get('IncrementalSyncStartTime')

        if m.get('IpAddress') is not None:
            self.ip_address = m.get('IpAddress')

        if m.get('LatestRecoveryPointTime') is not None:
            self.latest_recovery_point_time = m.get('LatestRecoveryPointTime')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('Operations') is not None:
            self.operations = m.get('Operations')

        if m.get('OriginalInstanceId') is not None:
            self.original_instance_id = m.get('OriginalInstanceId')

        if m.get('OsDetail') is not None:
            self.os_detail = m.get('OsDetail')

        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('PrimarySiteId') is not None:
            self.primary_site_id = m.get('PrimarySiteId')

        if m.get('RecoveredInstanceId') is not None:
            self.recovered_instance_id = m.get('RecoveredInstanceId')

        if m.get('RecoveredIpAddress') is not None:
            self.recovered_ip_address = m.get('RecoveredIpAddress')

        if m.get('RecoveryCpu') is not None:
            self.recovery_cpu = m.get('RecoveryCpu')

        if m.get('RecoveryEssdPerformanceLevel') is not None:
            self.recovery_essd_performance_level = m.get('RecoveryEssdPerformanceLevel')

        if m.get('RecoveryInstanceName') is not None:
            self.recovery_instance_name = m.get('RecoveryInstanceName')

        if m.get('RecoveryInstanceType') is not None:
            self.recovery_instance_type = m.get('RecoveryInstanceType')

        if m.get('RecoveryIpAddress') is not None:
            self.recovery_ip_address = m.get('RecoveryIpAddress')

        if m.get('RecoveryMemory') is not None:
            self.recovery_memory = m.get('RecoveryMemory')

        if m.get('RecoveryNetwork') is not None:
            self.recovery_network = m.get('RecoveryNetwork')

        if m.get('RecoveryPostScriptContent') is not None:
            self.recovery_post_script_content = m.get('RecoveryPostScriptContent')

        if m.get('RecoveryPostScriptType') is not None:
            self.recovery_post_script_type = m.get('RecoveryPostScriptType')

        if m.get('RecoveryReserveIp') is not None:
            self.recovery_reserve_ip = m.get('RecoveryReserveIp')

        if m.get('RecoveryUseDhcp') is not None:
            self.recovery_use_dhcp = m.get('RecoveryUseDhcp')

        if m.get('RecoveryUseEssd') is not None:
            self.recovery_use_essd = m.get('RecoveryUseEssd')

        if m.get('RecoveryUseSsd') is not None:
            self.recovery_use_ssd = m.get('RecoveryUseSsd')

        if m.get('ReplicationInfrastructureId') is not None:
            self.replication_infrastructure_id = m.get('ReplicationInfrastructureId')

        if m.get('ReplicationInfrastructureType') is not None:
            self.replication_infrastructure_type = m.get('ReplicationInfrastructureType')

        if m.get('ReplicationNetwork') is not None:
            self.replication_network = m.get('ReplicationNetwork')

        if m.get('ReplicationUseDhcp') is not None:
            self.replication_use_dhcp = m.get('ReplicationUseDhcp')

        if m.get('ReplicationUseEssd') is not None:
            self.replication_use_essd = m.get('ReplicationUseEssd')

        if m.get('ReplicationUseOriginalInstance') is not None:
            self.replication_use_original_instance = m.get('ReplicationUseOriginalInstance')

        if m.get('ReplicationUseSsd') is not None:
            self.replication_use_ssd = m.get('ReplicationUseSsd')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Rpo') is not None:
            self.rpo = m.get('Rpo')

        if m.get('SecondarySiteId') is not None:
            self.secondary_site_id = m.get('SecondarySiteId')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('SourceGatewayVersion') is not None:
            self.source_gateway_version = m.get('SourceGatewayVersion')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        if m.get('TargetGatewayVersion') is not None:
            self.target_gateway_version = m.get('TargetGatewayVersion')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        if m.get('TestFailoverStatus') is not None:
            self.test_failover_status = m.get('TestFailoverStatus')

        if m.get('TestRecoveredInstanceId') is not None:
            self.test_recovered_instance_id = m.get('TestRecoveredInstanceId')

        if m.get('TestRecoveredInstanceName') is not None:
            self.test_recovered_instance_name = m.get('TestRecoveredInstanceName')

        if m.get('TestRecoveredIpAddress') is not None:
            self.test_recovered_ip_address = m.get('TestRecoveredIpAddress')

        return self

