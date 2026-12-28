# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ListSupportAttackPathAssetRequest(DaraModel):
    def __init__(
        self,
        node_type: str = None,
        path_name: str = None,
        path_type: str = None,
        resource_directory_account_id: int = None,
        support_type: str = None,
    ):
        # The node type. Valid values:
        # - **start**: start node
        # - **end**: end node
        self.node_type = node_type
        # The path name.
        # 
        # > You can call [ListAvailableAttackPath](~~ListAvailableAttackPath~~) to query the path name.
        self.path_name = path_name
        # The path type.
        # > You can call [ListAvailableAttackPath](~~ListAvailableAttackPath~~) to query the path type.
        self.path_type = path_type
        # The ID of the member accounts of the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The support type. Valid values:
        # - **event**: attack path alert events
        # - **whitelist**: attack path whitelists
        # - **sensitive**: sensitive assets in attack paths
        # 
        # This parameter is required.
        self.support_type = support_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.node_type is not None:
            result['NodeType'] = self.node_type

        if self.path_name is not None:
            result['PathName'] = self.path_name

        if self.path_type is not None:
            result['PathType'] = self.path_type

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.support_type is not None:
            result['SupportType'] = self.support_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('NodeType') is not None:
            self.node_type = m.get('NodeType')

        if m.get('PathName') is not None:
            self.path_name = m.get('PathName')

        if m.get('PathType') is not None:
            self.path_type = m.get('PathType')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('SupportType') is not None:
            self.support_type = m.get('SupportType')

        return self

