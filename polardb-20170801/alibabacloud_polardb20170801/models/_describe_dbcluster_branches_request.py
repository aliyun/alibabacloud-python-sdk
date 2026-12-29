# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeDBClusterBranchesRequest(DaraModel):
    def __init__(
        self,
        dbcluster_id: str = None,
        page_number: int = None,
        page_size: int = None,
        status_only: bool = None,
    ):
        # The ID of the PolarDB for MySQL cluster.
        # 
        # This parameter is required.
        self.dbcluster_id = dbcluster_id
        # This parameter takes effect only when StatusOnly is set to false. Default value: 1. Minimum value: 1. If StatusOnly is set to true, this parameter is ignored and validated by the backend based on the query mode.
        self.page_number = page_number
        # This parameter takes effect only when StatusOnly is set to false. Default value: 30. Valid values: 1 to 100. If StatusOnly is set to true, this parameter is ignored and validated by the backend based on the query mode.
        self.page_size = page_size
        # Specifies whether to query only the persistent control status. Default value: true. If you set this parameter to true, the kernel branch list is not queried. If you explicitly set this parameter to false, the branch list and pagination information are returned.
        self.status_only = status_only

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.status_only is not None:
            result['StatusOnly'] = self.status_only

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('StatusOnly') is not None:
            self.status_only = m.get('StatusOnly')

        return self

