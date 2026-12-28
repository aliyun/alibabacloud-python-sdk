# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyPropertyScheduleConfigRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        schedule_time: str = None,
        type: str = None,
    ):
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The collection frequency of Asset Fingerprints. Valid values:
        # 
        # - **0**: disabled. No periodic automatic collection of Asset Fingerprints is performed.
        # - **1**: collected once every hour
        # - **3**: collected once every 3 hours
        # - **12**: collected once every 12 hours
        # - **24**: collected once a day
        # - **168**: collected once every 7 days
        # 
        # This parameter is required.
        self.schedule_time = schedule_time
        # The type of Asset Fingerprints for which the automatic collection frequency is to be modified. Valid values:
        # 
        # - **scheduler_port_period**: listening ports
        # - **scheduler_process_period**: running processes
        # - **scheduler_account_period**: account assets
        # - **scheduler_software_period**: software assets
        # - **scheduler_cron_period**: scheduled tasks
        # - **scheduler_sca_period**: middleware, databases, and web services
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

        if self.schedule_time is not None:
            result['ScheduleTime'] = self.schedule_time

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ScheduleTime') is not None:
            self.schedule_time = m.get('ScheduleTime')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

