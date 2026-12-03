# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class FailbackRequest(DaraModel):
    def __init__(
        self,
        recovery_cpu: int = None,
        recovery_infrastructure_id: str = None,
        recovery_instance_name: str = None,
        recovery_instance_type: str = None,
        recovery_ip_address: str = None,
        recovery_memory: int = None,
        recovery_network: str = None,
        recovery_point_id: str = None,
        recovery_post_script_content: str = None,
        recovery_post_script_type: str = None,
        recovery_reserve_ip: bool = None,
        recovery_use_dhcp: bool = None,
        security_token: str = None,
        server_id: str = None,
    ):
        # Number of CPU cores for the disaster recovery instance
        self.recovery_cpu = recovery_cpu
        # Recovery site infrastructure ID
        self.recovery_infrastructure_id = recovery_infrastructure_id
        # Instance name for disaster recovery
        self.recovery_instance_name = recovery_instance_name
        # Instance type for disaster recovery. If not specified, the system automatically selects an available instance type based on the number of CPU cores and memory size.
        self.recovery_instance_type = recovery_instance_type
        # Manually set the IP address for the failback instance
        self.recovery_ip_address = recovery_ip_address
        # Memory size for the disaster recovery instance, in MB
        self.recovery_memory = recovery_memory
        # VSwitch ID of the failback instance
        self.recovery_network = recovery_network
        # Recovery point ID
        self.recovery_point_id = recovery_point_id
        # Script content to run after the failback instance starts
        self.recovery_post_script_content = recovery_post_script_content
        # Script type to run after the failback instance starts
        self.recovery_post_script_type = recovery_post_script_type
        # Retain the original IP address for the failback instance
        self.recovery_reserve_ip = recovery_reserve_ip
        # Use DHCP to assign an IP address to the failback instance
        self.recovery_use_dhcp = recovery_use_dhcp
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
        if self.recovery_cpu is not None:
            result['RecoveryCpu'] = self.recovery_cpu

        if self.recovery_infrastructure_id is not None:
            result['RecoveryInfrastructureId'] = self.recovery_infrastructure_id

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

        if self.recovery_post_script_content is not None:
            result['RecoveryPostScriptContent'] = self.recovery_post_script_content

        if self.recovery_post_script_type is not None:
            result['RecoveryPostScriptType'] = self.recovery_post_script_type

        if self.recovery_reserve_ip is not None:
            result['RecoveryReserveIp'] = self.recovery_reserve_ip

        if self.recovery_use_dhcp is not None:
            result['RecoveryUseDhcp'] = self.recovery_use_dhcp

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RecoveryCpu') is not None:
            self.recovery_cpu = m.get('RecoveryCpu')

        if m.get('RecoveryInfrastructureId') is not None:
            self.recovery_infrastructure_id = m.get('RecoveryInfrastructureId')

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

        if m.get('RecoveryPostScriptContent') is not None:
            self.recovery_post_script_content = m.get('RecoveryPostScriptContent')

        if m.get('RecoveryPostScriptType') is not None:
            self.recovery_post_script_type = m.get('RecoveryPostScriptType')

        if m.get('RecoveryReserveIp') is not None:
            self.recovery_reserve_ip = m.get('RecoveryReserveIp')

        if m.get('RecoveryUseDhcp') is not None:
            self.recovery_use_dhcp = m.get('RecoveryUseDhcp')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        return self

