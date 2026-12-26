# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeAssetGroupRequest(DaraModel):
    def __init__(
        self,
        name: str = None,
        page_no: int = None,
        page_size: int = None,
        region: str = None,
        region_id: str = None,
        type: str = None,
    ):
        # The name of the asset group. For WAF, this parameter specifies the WAF instance ID.
        self.name = name
        # The page number.
        self.page_no = page_no
        # The number of entries to return on each page.
        self.page_size = page_size
        # The region ID of the asset instance.
        # 
        # This parameter is required.
        self.region = region
        # The region ID of the Anti-DDoS Origin instance.
        # 
        # > You can call [DescribeRegions](https://help.aliyun.com/document_detail/118703.html) to query all region IDs supported by Anti-DDoS Origin.
        self.region_id = region_id
        # The type of the asset group. Valid values:
        # - **waf**: WAF assets.
        # - **ga**: Global Accelerator (GA) assets.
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
        if self.name is not None:
            result['Name'] = self.name

        if self.page_no is not None:
            result['PageNo'] = self.page_no

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region is not None:
            result['Region'] = self.region

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PageNo') is not None:
            self.page_no = m.get('PageNo')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

