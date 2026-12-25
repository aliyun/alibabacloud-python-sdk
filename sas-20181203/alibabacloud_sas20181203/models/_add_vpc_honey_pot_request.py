# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddVpcHoneyPotRequest(DaraModel):
    def __init__(
        self,
        resource_directory_account_id: int = None,
        vpc_id: str = None,
    ):
        # The ID of the member accounts in the resource folder, which is an Alibaba Cloud account.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The ID of the VPC where you want to create the cloud honeypot.
        # > You can call the [DescribeVpcList](~~DescribeVpcList~~) operation to obtain the VPC ID from the InstanceId response parameter.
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
        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

