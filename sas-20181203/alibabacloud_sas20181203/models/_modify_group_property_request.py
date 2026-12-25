# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyGroupPropertyRequest(DaraModel):
    def __init__(
        self,
        data: str = None,
        resource_directory_account_id: int = None,
    ):
        # Specifies the new attributes of the server group after modification. The following section describes the parameters:
        # 
        # - **groupFlag**: The type of the server group. Valid values: **0** (default group) | **1** (other groups).
        # - **groupId**: The ID of the server group.
        # - **groupIndex**: The sort index of the group, in ascending order.
        # - **groupName**: The name of the server group. Set this parameter to the new name of the server group. The new name must be different from the original name.
        # 
        # > You can call the [DescribeAllGroups](~~DescribeAllGroups~~) operation to obtain the values of groupFlag and groupId. The values of groupFlag and groupId cannot be modified. Only the value of groupName can be modified.
        # 
        # This parameter is required.
        self.data = data
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            self.data = m.get('Data')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

