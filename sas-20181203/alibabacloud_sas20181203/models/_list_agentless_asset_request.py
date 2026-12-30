# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListAgentlessAssetRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        disk_type: str = None,
        instance_id: str = None,
        instance_ids: List[str] = None,
        instance_name: str = None,
        page_size: int = None,
        platform: str = None,
        resource_directory_account_id: int = None,
        scan_region_id: str = None,
        target_type: int = None,
    ):
        # The page number of the current page for paging in a paged query.
        self.current_page = current_page
        # The cloud disk type. Valid values:
        # 
        # - **system**: system cloud disk
        # 
        # - **data**: data cloud disk
        self.disk_type = disk_type
        # The ID of the asset instance.
        self.instance_id = instance_id
        # The list of asset instance IDs to query.
        self.instance_ids = instance_ids
        # The name of the asset instance.
        self.instance_name = instance_name
        # The maximum number of entries to return on each page for paging in a paged query.
        self.page_size = page_size
        # The operating system type.
        self.platform = platform
        # The ID of the Alibaba Cloud account that belongs to the member accounts in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The region ID.
        self.scan_region_id = scan_region_id
        # The object type to scan. Valid values:
        # 
        # - **3**: user snapshot
        # 
        # - **4**: custom image
        # 
        # This parameter is required. If it is not provided, the service returns InvalidTargetTypeParam (HTTP 400).
        self.target_type = target_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.disk_type is not None:
            result['DiskType'] = self.disk_type

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_ids is not None:
            result['InstanceIds'] = self.instance_ids

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.platform is not None:
            result['Platform'] = self.platform

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.scan_region_id is not None:
            result['ScanRegionId'] = self.scan_region_id

        if self.target_type is not None:
            result['TargetType'] = self.target_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('DiskType') is not None:
            self.disk_type = m.get('DiskType')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceIds') is not None:
            self.instance_ids = m.get('InstanceIds')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Platform') is not None:
            self.platform = m.get('Platform')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('ScanRegionId') is not None:
            self.scan_region_id = m.get('ScanRegionId')

        if m.get('TargetType') is not None:
            self.target_type = m.get('TargetType')

        return self

