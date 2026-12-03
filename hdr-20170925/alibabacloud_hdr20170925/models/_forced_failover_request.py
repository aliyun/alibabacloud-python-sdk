# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ForcedFailoverRequest(DaraModel):
    def __init__(
        self,
        eip_address_id: str = None,
        recovery_cpu: int = None,
        recovery_essd_performance_level: str = None,
        recovery_instance_name: str = None,
        recovery_instance_type: str = None,
        recovery_ip_address: str = None,
        recovery_memory: int = None,
        recovery_network: str = None,
        recovery_point_id: str = None,
        recovery_point_time: int = None,
        recovery_post_script_content: str = None,
        recovery_post_script_type: str = None,
        recovery_reserve_ip: bool = None,
        recovery_use_dhcp: bool = None,
        recovery_use_essd: bool = None,
        recovery_use_ssd: bool = None,
        security_token: str = None,
        server_id: str = None,
    ):
        # The ID of the elastic network interface (ENI) that is attached to the instance for failover.
        self.eip_address_id = eip_address_id
        # The number of vCPUs for the failover instance.
        self.recovery_cpu = recovery_cpu
        # The performance level (PL) of the ESSD. The supported PL is determined by the minimum cloud disk size.
        self.recovery_essd_performance_level = recovery_essd_performance_level
        # The name of the failover instance.
        self.recovery_instance_name = recovery_instance_name
        # The instance type of the failover instance.
        self.recovery_instance_type = recovery_instance_type
        # The IP address that is manually specified for the failover instance.
        self.recovery_ip_address = recovery_ip_address
        # The memory size of the failover instance.
        self.recovery_memory = recovery_memory
        # The ID of the vSwitch where the failover instance is located.
        self.recovery_network = recovery_network
        # The recovery point ID.
        self.recovery_point_id = recovery_point_id
        # The time of the recovery point.
        self.recovery_point_time = recovery_point_time
        # The content of the script to execute after the failover instance starts.
        self.recovery_post_script_content = recovery_post_script_content
        # The type of the script to execute after the failover instance starts.
        self.recovery_post_script_type = recovery_post_script_type
        # Indicates whether the failover instance retains the IP address of the source server.
        self.recovery_reserve_ip = recovery_reserve_ip
        # Indicates whether the failover instance uses Dynamic Host Configuration Protocol (DHCP) to assign an IP address.
        self.recovery_use_dhcp = recovery_use_dhcp
        # Indicates whether the cloud disks of the failover instance are Enhanced SSDs (ESSDs).
        self.recovery_use_essd = recovery_use_essd
        # Indicates whether the cloud disks of the failover instance are solid-state drives (SSDs).
        self.recovery_use_ssd = recovery_use_ssd
        self.security_token = security_token
        # The ID of the protected server.
        self.server_id = server_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.eip_address_id is not None:
            result['EipAddressId'] = self.eip_address_id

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

        if self.recovery_point_id is not None:
            result['RecoveryPointId'] = self.recovery_point_id

        if self.recovery_point_time is not None:
            result['RecoveryPointTime'] = self.recovery_point_time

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

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EipAddressId') is not None:
            self.eip_address_id = m.get('EipAddressId')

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

        if m.get('RecoveryPointId') is not None:
            self.recovery_point_id = m.get('RecoveryPointId')

        if m.get('RecoveryPointTime') is not None:
            self.recovery_point_time = m.get('RecoveryPointTime')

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

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        return self

