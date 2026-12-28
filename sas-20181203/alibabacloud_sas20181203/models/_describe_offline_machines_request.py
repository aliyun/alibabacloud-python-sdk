# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeOfflineMachinesRequest(DaraModel):
    def __init__(
        self,
        current_page: int = None,
        os: str = None,
        page_size: int = None,
        region_id_str: str = None,
        region_no: str = None,
        remark: str = None,
        resource_directory_account_id: int = None,
        source_ip: str = None,
        vendor: int = None,
    ):
        # The number of the page to return. Default value: **1**, which indicates that the first page is returned.
        self.current_page = current_page
        # The operating system.
        # > You can call the [DescribeCriteria](~~DescribeCriteria~~) operation and set **Name** to **osType** to obtain the supported operating systems from the **Values** field.
        self.os = os
        # The number of backup files to return on each page. In the paging Settings for a paged query, the default value is **5**, which indicates that 5 backup files are displayed on each page.
        self.page_size = page_size
        # The region where the server resides.
        # 
        # > You can call the [DescribeCriteria](~~DescribeCriteria~~) operation and set **Name** to **regionId** to obtain the supported regions from the **Values** field.
        self.region_id_str = region_id_str
        # The region where the server resides.
        # 
        # > You can call the [DescribeCriteria](~~DescribeCriteria~~) operation and set **Name** to **regionId** to obtain the supported regions from the **Values** field.
        self.region_no = region_no
        # The asset information to query. You can set this parameter to the asset name or public IP address.
        self.remark = remark
        # The ID of the member accounts (Alibaba Cloud account) in the resource folder.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The source IP address.
        self.source_ip = source_ip
        # The server vendor. Valid values:
        # 
        # - **0**: Alibaba Cloud asset
        # - **1**: Non-cloud asset
        # - **2**: IDC asset
        # - **3**, **4**, **5**, **7**: Other cloud asset
        # - **8**: Lightweight asset
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.os is not None:
            result['Os'] = self.os

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id_str is not None:
            result['RegionIdStr'] = self.region_id_str

        if self.region_no is not None:
            result['RegionNo'] = self.region_no

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.source_ip is not None:
            result['SourceIp'] = self.source_ip

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('Os') is not None:
            self.os = m.get('Os')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionIdStr') is not None:
            self.region_id_str = m.get('RegionIdStr')

        if m.get('RegionNo') is not None:
            self.region_no = m.get('RegionNo')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SourceIp') is not None:
            self.source_ip = m.get('SourceIp')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

