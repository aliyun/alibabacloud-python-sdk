# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeRestoreJobsRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        machine_remark: str = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
        status: str = None,
    ):
        # The page number of the page to return. Default value: **1**.
        # 
        # This parameter is required.
        self.current_page = current_page
        # The identifier of the server on which the anti-ransomware restoration task is executed, such as the IP address or name of the server.
        self.machine_remark = machine_remark
        # The number of restoration tasks displayed on each page. Default value: **10**, which indicates that 10 restoration tasks are displayed per page.
        # 
        # This parameter is required.
        self.page_size = page_size
        self.resource_directory_account_id = resource_directory_account_id
        # The restoration status. Valid values:
        # 
        # - **RUNNING**: The restoration task is running.
        # - **COMPLETE**: The restoration task is completed.
        # - **FAILED**: The restoration task failed.
        # - **CANCELING**: The restoration task is being canceled.
        # - **CANCELED**: The restoration task is canceled.
        # - **PARTIAL_COMPLETE**: The restoration task is partially completed.
        # - **CREATED**: The restoration task is created but has not started.
        # - **EXPIRED**: The restoration task is not updated.
        # - **QUEUED**: The restoration task is queued.
        # - **CLIENT_DELETED**: The anti-ransomware client is deleted, and the task failed.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.machine_remark is not None:
            result['MachineRemark'] = self.machine_remark

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('MachineRemark') is not None:
            self.machine_remark = m.get('MachineRemark')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

