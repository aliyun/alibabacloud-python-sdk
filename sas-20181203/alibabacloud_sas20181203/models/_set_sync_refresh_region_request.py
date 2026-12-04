# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class SetSyncRefreshRegionRequest(DaraModel):
    def __init__(
        self,
        default_region: int = None,
        region_ids: List[str] = None,
        resource_directory_account_id: int = None,
        vendor: str = None,
    ):
        # The access type of the multi-cloud site. Valid values:
        # - **0**: No default site is set. You can select this option.
        # - **1**: The current site is already the default site.
        self.default_region = default_region
        # The list of regions to synchronize for the current site.
        self.region_ids = region_ids
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The cloud asset vendor. Valid values:
        # 
        # - **Tencent**: Tencent Cloud
        # - **HUAWEICLOUD**: Huawei Cloud
        # - **Azure**: Azure
        # - **AWS**: AWS
        self.vendor = vendor

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.default_region is not None:
            result['DefaultRegion'] = self.default_region

        if self.region_ids is not None:
            result['RegionIds'] = self.region_ids

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vendor is not None:
            result['Vendor'] = self.vendor

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DefaultRegion') is not None:
            self.default_region = m.get('DefaultRegion')

        if m.get('RegionIds') is not None:
            self.region_ids = m.get('RegionIds')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Vendor') is not None:
            self.vendor = m.get('Vendor')

        return self

