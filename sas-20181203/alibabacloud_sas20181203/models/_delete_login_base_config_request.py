# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteLoginBaseConfigRequest(DaraModel):
    def __init__(
        self,
        config: str = None,
        resource_directory_account_id: int = None,
        target: str = None,
        type: str = None,
    ):
        # Specifies the detailed content of the configuration to delete. Different configuration types correspond to different configuration information. Valid values:
        # - **login_common_ip**: common logon IP address.  
        # Example: {"ip":"10.23.23.23"}
        # - **login_common_time**: common logon time.  
        # Example: {"startTime":"06:00:00","endTime":"16:00:00"}
        # - **login_common_account**: common logon account.  
        # Example: {"account":"test_account_001"}
        # - **login_common_location**: common logon location.  
        # Example: {"location":"Shanghai"}
        # 
        # This parameter is required.
        self.config = config
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # >To retrieve this parameter, invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation.
        self.resource_directory_account_id = resource_directory_account_id
        # Specifies the UUID of the server for which you want to delete the configuration.
        # > You can call the [DescribeCloudCenterInstances](~~DescribeCloudCenterInstances~~) operation to obtain the UUID of the server.
        self.target = target
        # Specifies the type of the common logon configuration to delete. Valid values:
        # - **login_common_ip**: common logon IP address
        # - **login_common_time**: common logon time
        # - **login_common_account**: common logon account
        # - **login_common_location**: common logon location
        # 
        # This parameter is required.
        self.type = type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.config is not None:
            result['Config'] = self.config

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.target is not None:
            result['Target'] = self.target

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Config') is not None:
            self.config = m.get('Config')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

