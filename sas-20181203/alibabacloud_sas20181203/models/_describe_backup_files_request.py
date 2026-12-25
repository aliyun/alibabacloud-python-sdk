# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeBackupFilesRequest(DaraModel):
    def __init__(
        self,
        current_page: str = None,
        page_size: str = None,
        path: str = None,
        resource_directory_account_id: int = None,
        snapshot_hash: str = None,
        uuid: str = None,
    ):
        # The number of the page to return. Default value: **1**, which indicates that the first page is returned.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The settings for the number of backup files to return on each page during paging in a paged query. Default value: **10**, which indicates that 10 backup files are returned on each page.
        # 
        # This parameter is required.
        self.page_size = page_size
        # The path of the backup policy file.
        self.path = path
        self.resource_directory_account_id = resource_directory_account_id
        # The hash value of the backup file version.
        # > You can first call the [DescribeUserBackupMachines](~~DescribeUserBackupMachines~~) operation to obtain the server UUID, and then call the [DescribeSnapshots](~~DescribeSnapshots~~) operation to query snapshots. You can obtain this parameter from the Snapshots[].SnapshotHash field in the response.
        # 
        # This parameter is required.
        self.snapshot_hash = snapshot_hash
        # The UUID of the server protected by the anti-ransomware policy.
        # > You can call the [DescribeUserBackupMachines](~~DescribeUserBackupMachines~~) operation to obtain this parameter.
        # 
        # This parameter is required.
        self.uuid = uuid

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.path is not None:
            result['Path'] = self.path

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.snapshot_hash is not None:
            result['SnapshotHash'] = self.snapshot_hash

        if self.uuid is not None:
            result['Uuid'] = self.uuid

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SnapshotHash') is not None:
            self.snapshot_hash = m.get('SnapshotHash')

        if m.get('Uuid') is not None:
            self.uuid = m.get('Uuid')

        return self

