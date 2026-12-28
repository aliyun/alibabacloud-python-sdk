# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribePropertyScheduleConfigRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        type: str = None,
    ):
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The type of Asset Fingerprints for the automatic collection frequency. Valid values:
        # 
        # - **scheduler_port_period**: listening ports
        # - **scheduler_process_period**: running processes
        # - **scheduler_account_period**: account assets
        # - **scheduler_software_period**: software assets
        # - **scheduler_cron_period**: scheduled tasks
        # - **scheduler_sca_period**: middleware
        # - **scheduler_autorun_period**: startup items
        # - **scheduler_lkm_period**: kernel modules
        # - **scheduler_sca_proxy_period**: web sites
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
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

