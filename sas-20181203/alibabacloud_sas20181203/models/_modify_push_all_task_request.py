# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyPushAllTaskRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        tasks: str = None,
        uuids: str = None,
    ):
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address.
        self.source_ip = source_ip
        # The check items for the security check. Separate multiple check items with commas (,). Valid values:
        # - **OVAL_ENTITY**: CVE vulnerabilities
        # - **CMS**: CMS vulnerabilities
        # - **SYSVUL**: system vulnerability
        # - **SCA**: application vulnerabilities
        # - **HEALTH_CHECK**: baselines
        # - **WEBSHELL**: web shells
        # - **PROC_SNAPSHOT**: processes
        # - **PORT_SNAPSHOT**: ports
        # - **ACCOUNT_SNAPSHOT**: accounts
        # - **SOFTWARE_SNAPSHOT**: software
        # - **SCA_SNAPSHOT**: middleware, databases, and web services
        # - **CROND_SNAPSHOT**: scheduled nodes
        # - **AUTORUN_SNAPSHOT**: startup items
        # - **LKM_SNAPSHOT**: kernel modules
        # - **SCA_PROXY_SNAPSHOT**: websites
        # 
        # This parameter is required.
        self.tasks = tasks
        # The UUIDs of the servers for which you want to perform security checks. Separate multiple UUIDs with commas (,).
        # 
        # This parameter is required.
        self.uuids = uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.tasks is not None:
            result['Tasks'] = self.tasks

        if self.uuids is not None:
            result['Uuids'] = self.uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Tasks') is not None:
            self.tasks = m.get('Tasks')

        if m.get('Uuids') is not None:
            self.uuids = m.get('Uuids')

        return self

