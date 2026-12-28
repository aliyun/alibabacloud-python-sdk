# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetValidDeductInstancesRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        modules: str = None,
        resource_directory_account_id: int = None,
        status: int = None,
    ):
        # Instance ID of the resource plan instance. You can call the [QueryResourcePackageInstances](https://www.alibabacloud.com/help/en/user-center/developer-reference/api-bssopenapi-2017-12-14-queryresourcepackageinstances) operation to query instance ID.
        self.instance_id = instance_id
        # The code of the resource plan name. Valid values:
        # 
        # - **sas_vul_dp_cn**: vulnerability resource plan
        # - **sas_cspm_dp_cn**: CSPM resource plan
        # - **sas_viruspackage_dp_cn**: Anti-virus Edition resource plan
        self.modules = modules
        # The ID of the member accounts in the resource folder. The ID is an Alibaba Cloud account ID.
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The status of the resource plan. Default value: valid. This parameter cannot be modified.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.modules is not None:
            result['Modules'] = self.modules

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('Modules') is not None:
            self.modules = m.get('Modules')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

