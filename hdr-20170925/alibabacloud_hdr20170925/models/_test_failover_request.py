# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TestFailoverRequest(DaraModel):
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
        # Elastic IP Address ID bound to the drill instance
        self.eip_address_id = eip_address_id
        # Number of CPU cores for the drill instance
        self.recovery_cpu = recovery_cpu
        # PL level of the ESSD disk. Supported PL levels are determined by the minimum cloud disk size.
        self.recovery_essd_performance_level = recovery_essd_performance_level
        # Instance name for the drill
        self.recovery_instance_name = recovery_instance_name
        # Instance type for the drill. If not specified, the system automatically finds an available instance type based on the specified number of CPU cores and memory size.
        self.recovery_instance_type = recovery_instance_type
        # IP address of the drill instance
        self.recovery_ip_address = recovery_ip_address
        # Memory size of the drill instance, in MB
        self.recovery_memory = recovery_memory
        # VSwitch ID where the drill instance resides
        self.recovery_network = recovery_network
        # Recovery point ID used by the drill instance
        self.recovery_point_id = recovery_point_id
        # Recovery point time. If the recovery point ID is not specified, query available recovery points based on the recovery point time.
        self.recovery_point_time = recovery_point_time
        # Script to execute after the drill instance starts
        self.recovery_post_script_content = recovery_post_script_content
        # Script type to execute after the drill instance starts. Options: SHELL
        self.recovery_post_script_type = recovery_post_script_type
        # Whether the drill instance retains the source machine\"s IP address (requires the VSwitch where the drill runs to include the corresponding CIDR block)
        self.recovery_reserve_ip = recovery_reserve_ip
        # Whether the drill instance uses DHCP to assign an IP address
        self.recovery_use_dhcp = recovery_use_dhcp
        # Whether the drill instance uses ESSD cloud disks
        self.recovery_use_essd = recovery_use_essd
        # Whether the drill instance uses SSD cloud disks
        self.recovery_use_ssd = recovery_use_ssd
        self.security_token = security_token
        # Protected server ID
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

