# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeClusterVulStatisticsRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        resource_directory_account_id: int = None,
        types: str = None,
    ):
        # The ID of the container cluster.
        # > Note: This parameter is actually required. If it is not provided, the API returns error code -101 (HTTP 400) with the error message "illegal parameter, param is clusterId".
        self.cluster_id = cluster_id
        self.resource_directory_account_id = resource_directory_account_id
        # The type of vulnerability that you want to query. Valid values:
        # 
        # - **cve**: Linux software vulnerabilities
        # - **app**: application vulnerabilities
        # - **sca**: software composition analysis (SCA) vulnerabilities
        self.types = types

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.types is not None:
            result['Types'] = self.types

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Types') is not None:
            self.types = m.get('Types')

        return self

