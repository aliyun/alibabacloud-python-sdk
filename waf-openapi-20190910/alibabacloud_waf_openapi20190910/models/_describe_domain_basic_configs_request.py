# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDomainBasicConfigsRequest(DaraModel):
    def __init__(
        self,
        access_type: str = None,
        cloud_native_product_id: int = None,
        domain_key: str = None,
        instance_id: str = None,
        page_number: int = None,
        page_size: int = None,
        region_id: str = None,
        resource_group_id: str = None,
    ):
        # The access mode of the domain name. This parameter is used to query domain configurations that are added to WAF for protection by using the specified access mode. Valid values:
        # 
        # - **waf-cloud-dns**: CNAME access.
        # - **waf-cloud-native**: transparent access.
        # 
        # If you do not specify this parameter, all domain configurations are queried.
        self.access_type = access_type
        # The origin server type. This parameter is used to query domain configurations that are added to WAF for protection in transparent access mode by using the specified origin server type. Valid values:
        # - **0**: ECS instance.
        # - **1**: CLB instance.
        # - **2**: ALB instance.
        # 
        # If you do not specify this parameter, all domain configurations are queried.
        self.cloud_native_product_id = cloud_native_product_id
        # The keyword of the domain name. This parameter is used to query domain configurations that contain the specified keyword.
        # 
        # If you do not specify this parameter, all domain configurations are queried.
        self.domain_key = domain_key
        # The ID of the WAF instance.
        # > You can call the [DescribeInstanceInfo](https://help.aliyun.com/document_detail/140857.html) operation to query the ID of the current WAF instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The page number for a paging query. Default value: **1**.
        self.page_number = page_number
        # The number of entries to return on each page for a paging query. Default value: **10**.
        self.page_size = page_size
        # The region where the WAF instance resides. Valid values:
        # 
        # - **cn-hangzhou**: the Chinese mainland.
        # 
        # - **ap-southeast-1**: outside the Chinese mainland.
        self.region_id = region_id
        # The ID of the resource group to which the website domain belongs in Resource Management.
        # 
        # If you do not specify this parameter, the default resource group is used.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_type is not None:
            result['AccessType'] = self.access_type

        if self.cloud_native_product_id is not None:
            result['CloudNativeProductId'] = self.cloud_native_product_id

        if self.domain_key is not None:
            result['DomainKey'] = self.domain_key

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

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
        if m.get('AccessType') is not None:
            self.access_type = m.get('AccessType')

        if m.get('CloudNativeProductId') is not None:
            self.cloud_native_product_id = m.get('CloudNativeProductId')

        if m.get('DomainKey') is not None:
            self.domain_key = m.get('DomainKey')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

