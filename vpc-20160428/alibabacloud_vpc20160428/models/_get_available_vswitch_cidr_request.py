# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetAvailableVSwitchCidrRequest(DaraModel):
    def __init__(
        self,
        cidr_mask: int = None,
        max_results: int = None,
        owner_account: str = None,
        owner_id: int = None,
        parent_cidr_block: str = None,
        region_id: str = None,
        resource_owner_account: str = None,
        resource_owner_id: int = None,
        vpc_id: str = None,
    ):
        # The mask length of the available vSwitch CIDR blocks to be queried.
        # 
        # Valid values: an integer less than or equal to 29.
        # 
        # This parameter is required.
        self.cidr_mask = cidr_mask
        # The maximum number of entries to return for this query. Default value: 5. Maximum value: 10.
        self.max_results = max_results
        self.owner_account = owner_account
        self.owner_id = owner_id
        # The parent CIDR block, which is used to limit the allocation scope of available vSwitch CIDR blocks. 
        # 
        # The value must be a CIDR block (primary or secondary) of the VPC or its subnet. The mask length must not be greater than the value of CidrMask. If this parameter is specified, the returned available vSwitch CIDR blocks are allocated within this parent CIDR block. If this parameter is not specified, the CIDR blocks are allocated from the primary and secondary CIDR blocks of the VPC in sequence by default.
        self.parent_cidr_block = parent_cidr_block
        # The region ID of the VPC.
        # 
        # You can call the [DescribeRegions](https://help.aliyun.com/document_detail/36063.html) operation to obtain the region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        self.resource_owner_account = resource_owner_account
        self.resource_owner_id = resource_owner_id
        # The ID of the VPC for which you want to query available vSwitch CIDR blocks.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cidr_mask is not None:
            result['CidrMask'] = self.cidr_mask

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.owner_account is not None:
            result['OwnerAccount'] = self.owner_account

        if self.owner_id is not None:
            result['OwnerId'] = self.owner_id

        if self.parent_cidr_block is not None:
            result['ParentCidrBlock'] = self.parent_cidr_block

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_owner_id is not None:
            result['ResourceOwnerId'] = self.resource_owner_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CidrMask') is not None:
            self.cidr_mask = m.get('CidrMask')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('OwnerAccount') is not None:
            self.owner_account = m.get('OwnerAccount')

        if m.get('OwnerId') is not None:
            self.owner_id = m.get('OwnerId')

        if m.get('ParentCidrBlock') is not None:
            self.parent_cidr_block = m.get('ParentCidrBlock')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceOwnerId') is not None:
            self.resource_owner_id = m.get('ResourceOwnerId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

