# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReversedRegisterServerRequest(DaraModel):
    def __init__(
        self,
        agent_version: str = None,
        boot_mode: str = None,
        cpu: int = None,
        disks: str = None,
        gateway_id: str = None,
        hostname: str = None,
        ip_address: str = None,
        memory: int = None,
        os_detail: str = None,
        os_type: str = None,
        security_token: str = None,
        server_id: str = None,
        user_uid: int = None,
        volumes: str = None,
    ):
        # The agent version.
        self.agent_version = agent_version
        # The boot mode.
        self.boot_mode = boot_mode
        # The number of CPU cores.
        self.cpu = cpu
        # The disk information.
        self.disks = disks
        # The ID of the gateway.
        self.gateway_id = gateway_id
        # The hostname.
        self.hostname = hostname
        # The internal IP address.
        self.ip_address = ip_address
        # The memory size.
        self.memory = memory
        # The operating system details.
        self.os_detail = os_detail
        # The operating system type.
        self.os_type = os_type
        self.security_token = security_token
        # The ID of the protected server.
        self.server_id = server_id
        # The UID of the Alibaba Cloud account to which the protected instance belongs.
        self.user_uid = user_uid
        # The data volume information.
        self.volumes = volumes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_version is not None:
            result['AgentVersion'] = self.agent_version

        if self.boot_mode is not None:
            result['BootMode'] = self.boot_mode

        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.disks is not None:
            result['Disks'] = self.disks

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.hostname is not None:
            result['Hostname'] = self.hostname

        if self.ip_address is not None:
            result['IpAddress'] = self.ip_address

        if self.memory is not None:
            result['Memory'] = self.memory

        if self.os_detail is not None:
            result['OsDetail'] = self.os_detail

        if self.os_type is not None:
            result['OsType'] = self.os_type

        if self.security_token is not None:
            result['SecurityToken'] = self.security_token

        if self.server_id is not None:
            result['ServerId'] = self.server_id

        if self.user_uid is not None:
            result['UserUid'] = self.user_uid

        if self.volumes is not None:
            result['Volumes'] = self.volumes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentVersion') is not None:
            self.agent_version = m.get('AgentVersion')

        if m.get('BootMode') is not None:
            self.boot_mode = m.get('BootMode')

        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('Disks') is not None:
            self.disks = m.get('Disks')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('Hostname') is not None:
            self.hostname = m.get('Hostname')

        if m.get('IpAddress') is not None:
            self.ip_address = m.get('IpAddress')

        if m.get('Memory') is not None:
            self.memory = m.get('Memory')

        if m.get('OsDetail') is not None:
            self.os_detail = m.get('OsDetail')

        if m.get('OsType') is not None:
            self.os_type = m.get('OsType')

        if m.get('SecurityToken') is not None:
            self.security_token = m.get('SecurityToken')

        if m.get('ServerId') is not None:
            self.server_id = m.get('ServerId')

        if m.get('UserUid') is not None:
            self.user_uid = m.get('UserUid')

        if m.get('Volumes') is not None:
            self.volumes = m.get('Volumes')

        return self

