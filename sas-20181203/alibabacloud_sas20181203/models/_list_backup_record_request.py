# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListBackupRecordRequest(DaraModel):
    def __init__(
        self,
        backup_end_time: int = None,
        backup_start_time: int = None,
        current_page: int = None,
        machine_remark: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        status_list: List[str] = None,
    ):
        # The end time of the backup. The time is a timestamp in milliseconds.
        self.backup_end_time = backup_end_time
        # The start time of the backup. The time is a timestamp in milliseconds.
        self.backup_start_time = backup_start_time
        # The page number of the returned page. Default value: **1**.
        self.current_page = current_page
        # The identification information of the server protected by the anti-ransomware policy that you want to query. You can enter the IP address or instance ID of the server.
        self.machine_remark = machine_remark
        # The maximum number of entries to return on each page in a paging query. Default value: 20. If you leave this parameter empty, 20 entries are returned by default.
        # > Do not leave the PageSize parameter empty.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The list of backup task statuses. Valid values:
        # - **BACKUP_COMPLETE**: Backup succeeded.
        # - **BACKUP_FAILED**: Backup failed.
        # - **PARTIAL_COMPLETE**: Backup partially succeeded.
        self.status_list = status_list

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_end_time is not None:
            result['BackupEndTime'] = self.backup_end_time

        if self.backup_start_time is not None:
            result['BackupStartTime'] = self.backup_start_time

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.machine_remark is not None:
            result['MachineRemark'] = self.machine_remark

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status_list is not None:
            result['StatusList'] = self.status_list

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BackupEndTime') is not None:
            self.backup_end_time = m.get('BackupEndTime')

        if m.get('BackupStartTime') is not None:
            self.backup_start_time = m.get('BackupStartTime')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('MachineRemark') is not None:
            self.machine_remark = m.get('MachineRemark')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('StatusList') is not None:
            self.status_list = m.get('StatusList')

        return self

