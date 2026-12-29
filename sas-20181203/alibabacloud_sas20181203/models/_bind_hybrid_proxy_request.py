# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class BindHybridProxyRequest(DaraModel):
    def __init__(
        self,
        cluster_name: str = None,
        resource_directory_account_id: int = None,
        yundun_uuids: List[str] = None,
    ):
        # The name of the proxy cluster.
        # 
        # This parameter is required.
        self.cluster_name = cluster_name
        # The ID of the member accounts in the resource folder. The member accounts are Alibaba Cloud accounts.
        # >You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to query the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The UUIDs of the machines to connect to the proxy.
        # 
        # This parameter is required.
        self.yundun_uuids = yundun_uuids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.yundun_uuids is not None:
            result['YundunUuids'] = self.yundun_uuids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('YundunUuids') is not None:
            self.yundun_uuids = m.get('YundunUuids')

        return self

