# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyClientUserDefineRuleRequest(DaraModel):
    def __init__(
        self,
        action_type: int = None,
        cmdline: str = None,
        direction: str = None,
        domain: str = None,
        file_path: str = None,
        ip: str = None,
        id: int = None,
        md_5list: str = None,
        name: str = None,
        new_file_path: str = None,
        parent_cmdline: str = None,
        parent_proc_path: str = None,
        platform: str = None,
        port: int = None,
        port_str: str = None,
        proc_path: str = None,
        registry_content: str = None,
        registry_key: str = None,
        resource_directory_account_id: int = None,
        type: int = None,
    ):
        # The operation type. Valid values:
        # 
        # - **0**: Adds to the whitelist.
        # - **1**: Adds to the blacklist.
        # 
        # This parameter is required.
        self.action_type = action_type
        # The command line.
        self.cmdline = cmdline
        # The traffic direction for common IP rules (Type 9). A value of in indicates inbound traffic, and a value of out indicates outbound traffic.
        self.direction = direction
        # The domain name.
        self.domain = domain
        # The file path.
        self.file_path = file_path
        # The IP address.
        self.ip = ip
        # The ID of the custom rule.
        # 
        # >You can call the [ListClientUserDefineRules](~~ListClientUserDefineRules~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.id = id
        # The list of process hashes.
        self.md_5list = md_5list
        # The rule name.
        # > Note: If the name length exceeds the limit, the operation returns UserDefineRuleNameTooLong (HTTP 400) and the error message The user-defined rule name is too long.
        self.name = name
        # The new file path for file renaming.
        self.new_file_path = new_file_path
        # The parent command line.
        self.parent_cmdline = parent_cmdline
        # The parent process path.
        self.parent_proc_path = parent_proc_path
        # The operating system to which the rule applies. Specify the platform based on the rule type (Type). Valid values:
        # 
        # - **linux**: Linux operating system. Supported rule types are 2, 3, 4, 6, 7, 8, and 9.
        # - **windows**: Windows operating system. Supported rule types are 2, 3, 4, 5, 6, 7, 8, and 9.
        # - **all**: All operating systems. Supported rule types are 1 and 10.
        self.platform = platform
        # The port number. **[Deprecated]**
        self.port = port
        # The port number. Valid values: 1 to 65535.
        self.port_str = port_str
        # The process path.
        self.proc_path = proc_path
        # The registry value.
        self.registry_content = registry_content
        # The registry key.
        self.registry_key = registry_key
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The rule type. Valid values:
        # 
        # - **1**: process hash
        # - **2**: command line
        # - **3**: process network
        # - **4**: file read and write
        # - **5**: registry operation
        # - **6**: dynamic-link library loading
        # - **7**: file renaming
        # 
        # This parameter is required. If this parameter is not provided, the service returns InvalidUserDefineRuleType (HTTP 400) and the error message Invalid Type value.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_type is not None:
            result['ActionType'] = self.action_type

        if self.cmdline is not None:
            result['Cmdline'] = self.cmdline

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.domain is not None:
            result['Domain'] = self.domain

        if self.file_path is not None:
            result['FilePath'] = self.file_path

        if self.ip is not None:
            result['IP'] = self.ip

        if self.id is not None:
            result['Id'] = self.id

        if self.md_5list is not None:
            result['Md5List'] = self.md_5list

        if self.name is not None:
            result['Name'] = self.name

        if self.new_file_path is not None:
            result['NewFilePath'] = self.new_file_path

        if self.parent_cmdline is not None:
            result['ParentCmdline'] = self.parent_cmdline

        if self.parent_proc_path is not None:
            result['ParentProcPath'] = self.parent_proc_path

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.port is not None:
            result['Port'] = self.port

        if self.port_str is not None:
            result['PortStr'] = self.port_str

        if self.proc_path is not None:
            result['ProcPath'] = self.proc_path

        if self.registry_content is not None:
            result['RegistryContent'] = self.registry_content

        if self.registry_key is not None:
            result['RegistryKey'] = self.registry_key

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionType') is not None:
            self.action_type = m.get('ActionType')

        if m.get('Cmdline') is not None:
            self.cmdline = m.get('Cmdline')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Domain') is not None:
            self.domain = m.get('Domain')

        if m.get('FilePath') is not None:
            self.file_path = m.get('FilePath')

        if m.get('IP') is not None:
            self.ip = m.get('IP')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('Md5List') is not None:
            self.md_5list = m.get('Md5List')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('NewFilePath') is not None:
            self.new_file_path = m.get('NewFilePath')

        if m.get('ParentCmdline') is not None:
            self.parent_cmdline = m.get('ParentCmdline')

        if m.get('ParentProcPath') is not None:
            self.parent_proc_path = m.get('ParentProcPath')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('Port') is not None:
            self.port = m.get('Port')

        if m.get('PortStr') is not None:
            self.port_str = m.get('PortStr')

        if m.get('ProcPath') is not None:
            self.proc_path = m.get('ProcPath')

        if m.get('RegistryContent') is not None:
            self.registry_content = m.get('RegistryContent')

        if m.get('RegistryKey') is not None:
            self.registry_key = m.get('RegistryKey')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

