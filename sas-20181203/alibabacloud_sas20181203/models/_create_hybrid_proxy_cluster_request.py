# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateHybridProxyClusterRequest(DaraModel):
    def __init__(
        self,
        cluster_name: str = None,
        ip: str = None,
        remark: str = None,
        resource_directory_account_id: int = None,
    ):
        # The name of the cluster. This parameter is required. The cluster name must be unique within the same account. If a duplicate name is used, DataExists is returned.
        # 
        # This parameter is required.
        self.cluster_name = cluster_name
        # The access address of the cluster.
        # > The access IP address or domain name.
        # 
        # This parameter is required. If it is not provided, ILLEGAL_PARAM is returned.
        self.ip = ip
        # The description of the cluster.
        self.remark = remark
        # The ID of the resource folder member accounts (Alibaba Cloud account).
        # > Invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.ip is not None:
            result['Ip'] = self.ip

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('Ip') is not None:
            self.ip = m.get('Ip')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

