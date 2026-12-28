# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class GetInterceptionSummaryRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        exclude_cluster_types: List[str] = None,
        resource_directory_account_id: int = None,
    ):
        # The ID of the cluster to query. This parameter applies only to the InterceptionCountInDays response parameter. You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to obtain the cluster ID.
        self.cluster_id = cluster_id
        # The list of excluded cluster types.
        self.exclude_cluster_types = exclude_cluster_types
        # The ID of the member accounts of the resource folder (Alibaba Cloud account). You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.exclude_cluster_types is not None:
            result['ExcludeClusterTypes'] = self.exclude_cluster_types

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ExcludeClusterTypes') is not None:
            self.exclude_cluster_types = m.get('ExcludeClusterTypes')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

