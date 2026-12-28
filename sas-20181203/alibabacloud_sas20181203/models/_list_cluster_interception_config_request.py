# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class ListClusterInterceptionConfigRequest(DaraModel):
    def __init__(
        self,
        cluster_cnnfstatus: int = None,
        cluster_id: str = None,
        cluster_name: str = None,
        current_page: int = None,
        exclude_cluster_types: List[str] = None,
        page_size: int = None,
        resource_directory_account_id: int = None,
    ):
        # The status of the container firewall for the cluster. Valid values:
        # - **-1**: Unknown.
        # - **0**: Abnormal.
        # - **1**: Normal.
        # - **2**: Normal and pending confirmation.
        self.cluster_cnnfstatus = cluster_cnnfstatus
        # The ID of the container cluster. You can call the [DescribeContainerInstances](~~DescribeContainerInstances~~) operation to obtain the value of this parameter.
        self.cluster_id = cluster_id
        # The name of the cluster.
        self.cluster_name = cluster_name
        # The page number of the page to return. Default value: 1.
        self.current_page = current_page
        # The list of excluded cluster types.
        self.exclude_cluster_types = exclude_cluster_types
        # The maximum number of entries to return on each page during paging for a paged query. Default value: 20.
        self.page_size = page_size
        # The ID of the member accounts in the resource folder (Alibaba Cloud account). You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain the value of this parameter.
        self.resource_directory_account_id = resource_directory_account_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_cnnfstatus is not None:
            result['ClusterCNNFStatus'] = self.cluster_cnnfstatus

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.current_page is not None:
            result['CurrentPage'] = self.current_page

        if self.exclude_cluster_types is not None:
            result['ExcludeClusterTypes'] = self.exclude_cluster_types

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterCNNFStatus') is not None:
            self.cluster_cnnfstatus = m.get('ClusterCNNFStatus')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('CurrentPage') is not None:
            self.current_page = m.get('CurrentPage')

        if m.get('ExcludeClusterTypes') is not None:
            self.exclude_cluster_types = m.get('ExcludeClusterTypes')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        return self

