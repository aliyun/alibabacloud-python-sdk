# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpcipam20230228 import models as main_models
from darabonba.model import DaraModel

class ListIpamPoolsRequest(DaraModel):
    def __init__(
        self,
        ip_version: str = None,
        ipam_pool_ids: List[str] = None,
        ipam_pool_name: str = None,
        ipam_scope_id: str = None,
        ipv_6isp: str = None,
        ipv_6network_border_group: str = None,
        is_shared: bool = None,
        max_results: int = None,
        next_token: str = None,
        owner_account: str = None,
        owner_id: int = None,
        pool_region_id: str = None,
        region_id: str = None,
        resource_group_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        source_ipam_pool_id: str = None,
        tags: List[main_models.ListIpamPoolsRequestTags] = None,
    ):
        # The IP version. Valid values:
        # 
        # - **IPv4**: IPv4.
        # 
        # - **IPv6**: IPv6.
        self.ip_version = ip_version
        # The instance IDs of the IPAM pools. Valid values of N: 1 to 100. You can query up to 100 IPAM pools at a time.
        self.ipam_pool_ids = ipam_pool_ids
        # The name of the IPAM pool.
        # 
        # The name must be 1 to 128 characters in length and cannot start with `http://` or `https://`.
        self.ipam_pool_name = ipam_pool_name
        # The instance ID of the IPAM scope.
        self.ipam_scope_id = ipam_scope_id
        # The ISP type of the IPv6 CIDR block. This parameter takes effect only for public IPv6 pools. Valid values:
        # 
        # - **BGP** (default): Alibaba Cloud BGP IPv6.
        # - **ChinaMobile**: China Mobile (single line).
        # - **ChinaUnicom**: China Unicom (single line).
        # - **ChinaTelecom**: China Telecom (single line).
        # 
        # > If you are added to the whitelist for single-line bandwidth, you can set this parameter to **ChinaTelecom**, **ChinaUnicom**, or **ChinaMobile**.
        self.ipv_6isp = ipv_6isp
        # The network border group of the IPv6 CIDR block. This parameter takes effect only for public IPv6 pools.
        self.ipv_6network_border_group = ipv_6network_border_group
        # Specifies whether the IPAM pool is shared.
        self.is_shared = is_shared
        # The maximum number of entries to return for a paginated query. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The token for the next query. Valid values:
        # - If this is the first query or no next query is required, you do not need to specify this parameter.
        # - If a next query is required, set the value to the NextToken value returned from the previous API call.
        self.next_token = next_token
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The region where the IPAM pool takes effect.
        self.pool_region_id = pool_region_id
        # The ID of the hosted region for IPAM. You can call the [DescribeRegions](https://help.aliyun.com/document_detail/36063.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the resource group to which the IPAM pool belongs.
        self.resource_group_id = resource_group_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The instance ID of the source IPAM pool.
        self.source_ipam_pool_id = source_ipam_pool_id
        # The tag list.
        self.tags = tags

    def validate(self):
        if self.tags:
            for v1 in self.tags:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.ip_version is not None:
            result['IpVersion'] = self.ip_version

        if self.ipam_pool_ids is not None:
            result['IpamPoolIds'] = self.ipam_pool_ids

        if self.ipam_pool_name is not None:
            result['IpamPoolName'] = self.ipam_pool_name

        if self.ipam_scope_id is not None:
            result['IpamScopeId'] = self.ipam_scope_id

        if self.ipv_6isp is not None:
            result['Ipv6Isp'] = self.ipv_6isp

        if self.ipv_6network_border_group is not None:
            result['Ipv6NetworkBorderGroup'] = self.ipv_6network_border_group

        if self.is_shared is not None:
            result['IsShared'] = self.is_shared

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.pool_region_id is not None:
            result['PoolRegionId'] = self.pool_region_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.source_ipam_pool_id is not None:
            result['SourceIpamPoolId'] = self.source_ipam_pool_id

        result['Tags'] = []
        if self.tags is not None:
            for k1 in self.tags:
                result['Tags'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IpVersion') is not None:
            self.ip_version = m.get('IpVersion')

        if m.get('IpamPoolIds') is not None:
            self.ipam_pool_ids = m.get('IpamPoolIds')

        if m.get('IpamPoolName') is not None:
            self.ipam_pool_name = m.get('IpamPoolName')

        if m.get('IpamScopeId') is not None:
            self.ipam_scope_id = m.get('IpamScopeId')

        if m.get('Ipv6Isp') is not None:
            self.ipv_6isp = m.get('Ipv6Isp')

        if m.get('Ipv6NetworkBorderGroup') is not None:
            self.ipv_6network_border_group = m.get('Ipv6NetworkBorderGroup')

        if m.get('IsShared') is not None:
            self.is_shared = m.get('IsShared')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('PoolRegionId') is not None:
            self.pool_region_id = m.get('PoolRegionId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('SourceIpamPoolId') is not None:
            self.source_ipam_pool_id = m.get('SourceIpamPoolId')

        self.tags = []
        if m.get('Tags') is not None:
            for k1 in m.get('Tags'):
                temp_model = main_models.ListIpamPoolsRequestTags()
                self.tags.append(temp_model.from_map(k1))

        return self

class ListIpamPoolsRequestTags(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The tag key. You can specify up to 20 tag keys. The tag key cannot be an empty string.
        # 
        # A tag key can be up to 64 characters in length. It must start with a letter or a Chinese character and can contain digits, periods (.), underscores (_), and hyphens (-). It cannot start with `aliyun` or `acs:` and cannot contain `http://` or `https://`.
        self.key = key
        # The tag value. You can specify up to 20 tag values. The tag value can be an empty string.
        # 
        # A tag value can be up to 128 characters in length and cannot contain `http://` or `https://`.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

