# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyVpcCidrBlockRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dry_run: bool = None,
        original_cidr_block: str = None,
        region_id: str = None,
        target_cidr_block: str = None,
        vpc_id: str = None,
    ):
        # The client token that is used to ensure the idempotence of the request.
        # 
        # You can use the client to generate the value, but you must ensure that it is unique among different requests. The client token can contain only ASCII characters.
        # 
        # > If you do not specify this parameter, the system automatically uses the **RequestId** of the API request as the **ClientToken**. The **RequestId** of each API request is unique.
        self.client_token = client_token
        # Specifies whether to perform only a dry run on the request. Valid values:
        # - **true**: sends a dry run request and does not modify the CIDR block of the virtual private cloud (VPC). If the request fails the dry run, an error is returned. If the request passes the dry run, the `DryRunOperation` error code is returned.
        # - **false** (default): sends a normal request. If the request passes the dry run, an HTTP 2xx status code is returned and the modification is performed.
        self.dry_run = dry_run
        # The original CIDR block of the VPC that you want to modify. Both primary and secondary CIDR blocks are supported.
        # 
        # This parameter is required.
        self.original_cidr_block = original_cidr_block
        # The region ID of the VPC.
        # 
        # You can call the [DescribeRegions](https://help.aliyun.com/document_detail/36063.html) operation to query region IDs.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The target CIDR block of the VPC.
        # 
        # This parameter is required.
        self.target_cidr_block = target_cidr_block
        # The ID of the VPC.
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
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.original_cidr_block is not None:
            result['OriginalCidrBlock'] = self.original_cidr_block

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.target_cidr_block is not None:
            result['TargetCidrBlock'] = self.target_cidr_block

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('OriginalCidrBlock') is not None:
            self.original_cidr_block = m.get('OriginalCidrBlock')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TargetCidrBlock') is not None:
            self.target_cidr_block = m.get('TargetCidrBlock')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

