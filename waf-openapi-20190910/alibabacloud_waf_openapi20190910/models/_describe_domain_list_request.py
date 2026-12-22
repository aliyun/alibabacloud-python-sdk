# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeDomainListRequest(DaraModel):
    def __init__(
        self,
        domain_name: str = None,
        domain_names: List[str] = None,
        instance_id: str = None,
        is_sub: int = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The domain name to query.
        # 
        # You can specify this parameter to check whether a domain name is added to WAF protection by using prefix matching.
        self.domain_name = domain_name
        # The domain names to query.
        # 
        # You can specify this parameter to check whether multiple domain names are added to WAF protection by using fuzzy match.
        self.domain_names = domain_names
        # The ID of the WAF instance.
        # 
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query the ID of the WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The type of domain names to query. Valid values:
        # 
        # - **0** (default): Queries all domain names, including exact domain names and wildcard domain names.
        # - **1**: Queries only exact domain names.
        self.is_sub = is_sub
        # The number of the page to return for a paged query when paging is used. Default value: **1**, which indicates the first page.
        self.page_number = page_number
        # The number of entries to return on each page for a paged query when paging is used. Default value: **10**, which indicates 10 entries per page.
        self.page_size = page_size
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland
        # 
        # - **ap-southeast-1**: outside the Chinese mainland
        self.region_id = region_id
        # The ID of the resource group to which the WAF instance belongs in Resource Management. By default, this parameter is empty, which indicates the default resource group.
        # 
        # For more information about resource groups, see [Create a resource group](https://help.aliyun.com/document_detail/94485.html).
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.domain_name is not None:
            result['DomainName'] = self.domain_name

        if self.domain_names is not None:
            result['DomainNames'] = self.domain_names

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.is_sub is not None:
            result['IsSub'] = self.is_sub

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DomainName') is not None:
            self.domain_name = m.get('DomainName')

        if m.get('DomainNames') is not None:
            self.domain_names = m.get('DomainNames')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('IsSub') is not None:
            self.is_sub = m.get('IsSub')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

