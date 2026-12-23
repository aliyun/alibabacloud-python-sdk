# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddProtectVpcListRequest(DaraModel):
    def __init__(
        self,
        add_vpc_instance_id_list: str = None,
        del_vpc_instance_id_list: str = None,
        resource_directory_account_id: int = None,
    ):
        # The list of VPC-connected instance IDs to add.
        # > Call the [DescribeVpcList](~~DescribeVpcList~~) operation to obtain this parameter.
        self.add_vpc_instance_id_list = add_vpc_instance_id_list
        # The list of VPC-connected instance IDs to delete.
        # > Call the [DescribeVpcList](~~DescribeVpcList~~) operation to obtain this parameter.
        self.del_vpc_instance_id_list = del_vpc_instance_id_list
        # The ID of the member account in the resource folder (Alibaba Cloud account).
        # > Call the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.add_vpc_instance_id_list is not None:
            result['AddVpcInstanceIdList'] = self.add_vpc_instance_id_list

        if self.del_vpc_instance_id_list is not None:
            result['DelVpcInstanceIdList'] = self.del_vpc_instance_id_list

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AddVpcInstanceIdList') is not None:
            self.add_vpc_instance_id_list = m.get('AddVpcInstanceIdList')

        if m.get('DelVpcInstanceIdList') is not None:
            self.del_vpc_instance_id_list = m.get('DelVpcInstanceIdList')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

