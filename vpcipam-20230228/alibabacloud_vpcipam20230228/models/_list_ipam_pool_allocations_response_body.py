# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_vpcipam20230228 import models as main_models
from darabonba.model import DaraModel

class ListIpamPoolAllocationsResponseBody(DaraModel):
    def __init__(
        self,
        count: int = None,
        ipam_pool_allocations: List[main_models.ListIpamPoolAllocationsResponseBodyIpamPoolAllocations] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The number of entries returned for the paginated query.
        self.count = count
        # The list of CIDR allocations of the IPAM pool.
        self.ipam_pool_allocations = ipam_pool_allocations
        # The maximum number of entries to return for a paginated query. Valid values: 1 to 100. Default value: 10.
        self.max_results = max_results
        # The token for the next query. Valid values:
        # - If **NextToken** is empty, no subsequent query is available.
        # - If **NextToken** has a return value, the value indicates the token for the next query.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of entries that meet the request conditions.
        self.total_count = total_count

    def validate(self):
        if self.ipam_pool_allocations:
            for v1 in self.ipam_pool_allocations:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.count is not None:
            result['Count'] = self.count

        result['IpamPoolAllocations'] = []
        if self.ipam_pool_allocations is not None:
            for k1 in self.ipam_pool_allocations:
                result['IpamPoolAllocations'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Count') is not None:
            self.count = m.get('Count')

        self.ipam_pool_allocations = []
        if m.get('IpamPoolAllocations') is not None:
            for k1 in m.get('IpamPoolAllocations'):
                temp_model = main_models.ListIpamPoolAllocationsResponseBodyIpamPoolAllocations()
                self.ipam_pool_allocations.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListIpamPoolAllocationsResponseBodyIpamPoolAllocations(DaraModel):
    def __init__(
        self,
        cidr: str = None,
        creation_time: str = None,
        ipam_pool_allocation_description: str = None,
        ipam_pool_allocation_id: str = None,
        ipam_pool_allocation_name: str = None,
        ipam_pool_id: str = None,
        region_id: str = None,
        resource_id: str = None,
        resource_owner_id: int = None,
        resource_region_id: str = None,
        resource_type: str = None,
        source_cidr: str = None,
        status: str = None,
    ):
        # The allocated CIDR block.
        self.cidr = cidr
        # The time when the instance was created. The time follows the ISO 8601 standard in the UTC time zone.
        self.creation_time = creation_time
        # The description of the CIDR allocation of the IPAM pool.
        self.ipam_pool_allocation_description = ipam_pool_allocation_description
        # The instance ID of the CIDR block that you allocate from the IPAM pool.
        self.ipam_pool_allocation_id = ipam_pool_allocation_id
        # The name of the CIDR allocation of the IPAM pool.
        self.ipam_pool_allocation_name = ipam_pool_allocation_name
        # The instance ID of the IPAM pool.
        self.ipam_pool_id = ipam_pool_id
        # The region of the IPAM pool to which the CIDR allocation belongs.
        # 
        # > If the IPAM pool to which the CIDR allocation belongs has a region attribute, this value is the region of the IPAM pool. If the IPAM pool does not have a region attribute, this value is the hosted region of the IPAM.
        self.region_id = region_id
        # The ID of the resource to which the CIDR block is allocated.
        self.resource_id = resource_id
        # The ID of the Alibaba Cloud account that has resource ownership.
        self.resource_owner_id = resource_owner_id
        # The ID of the region where the resource takes effect.
        self.resource_region_id = resource_region_id
        # The type of the resource to which the CIDR block is allocated. Valid values:
        # 
        # - **VPC**: The resource is a VPC.
        # - **IpamPool**: The resource is a subpool.
        # - **Custom**: The resource is a custom reserved CIDR block.
        self.resource_type = resource_type
        # The source CIDR block.
        self.source_cidr = source_cidr
        # The status of the instance. Valid values:
        # 
        # - **Created**: The instance is created.
        # - **Deleted**: The instance is deleted.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cidr is not None:
            result['Cidr'] = self.cidr

        if self.creation_time is not None:
            result['CreationTime'] = self.creation_time

        if self.ipam_pool_allocation_description is not None:
            result['IpamPoolAllocationDescription'] = self.ipam_pool_allocation_description

        if self.ipam_pool_allocation_id is not None:
            result['IpamPoolAllocationId'] = self.ipam_pool_allocation_id

        if self.ipam_pool_allocation_name is not None:
            result['IpamPoolAllocationName'] = self.ipam_pool_allocation_name

        if self.ipam_pool_id is not None:
            result['IpamPoolId'] = self.ipam_pool_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.resource_region_id is not None:
            result['ResourceRegionId'] = self.resource_region_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.source_cidr is not None:
            result['SourceCidr'] = self.source_cidr

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cidr') is not None:
            self.cidr = m.get('Cidr')

        if m.get('CreationTime') is not None:
            self.creation_time = m.get('CreationTime')

        if m.get('IpamPoolAllocationDescription') is not None:
            self.ipam_pool_allocation_description = m.get('IpamPoolAllocationDescription')

        if m.get('IpamPoolAllocationId') is not None:
            self.ipam_pool_allocation_id = m.get('IpamPoolAllocationId')

        if m.get('IpamPoolAllocationName') is not None:
            self.ipam_pool_allocation_name = m.get('IpamPoolAllocationName')

        if m.get('IpamPoolId') is not None:
            self.ipam_pool_id = m.get('IpamPoolId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('ResourceRegionId') is not None:
            self.resource_region_id = m.get('ResourceRegionId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('SourceCidr') is not None:
            self.source_cidr = m.get('SourceCidr')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

