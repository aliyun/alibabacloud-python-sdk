# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_polardb20170801 import models as main_models
from darabonba.model import DaraModel

class DescribeDBClusterBranchesResponseBody(DaraModel):
    def __init__(
        self,
        branch_enabled: bool = None,
        connection_pool_disabled: bool = None,
        dbcluster_id: str = None,
        items: List[main_models.DescribeDBClusterBranchesResponseBodyItems] = None,
        page_number: int = None,
        page_size: int = None,
        request_id: str = None,
        status: str = None,
        total_count: int = None,
    ):
        # Indicates whether the branch feature is enabled.
        self.branch_enabled = branch_enabled
        # Indicates whether the proxy connection pool is disabled due to the branch feature.
        self.connection_pool_disabled = connection_pool_disabled
        # The ID of the PolarDB for MySQL cluster.
        self.dbcluster_id = dbcluster_id
        # This field is returned only when StatusOnly is set to false. An empty array in list mode has a different meaning from the absence of this field in status mode.
        self.items = items
        # This field is returned only in branch list mode. It is not returned in status query mode.
        self.page_number = page_number
        # This field is returned only in branch list mode. It is not returned in status query mode.
        self.page_size = page_size
        # The ID of the request.
        self.request_id = request_id
        # The status of the branch feature. Valid values: ON, OFF, and UNKNOWN. ON indicates that the feature is enabled. OFF indicates that the feature is disabled. UNKNOWN indicates that the control status cannot be determined. The backend status is retained, and UNKNOWN is not converted to OFF.
        self.status = status
        # This field is returned only in branch list mode. It is not returned in status query mode.
        self.total_count = total_count

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.branch_enabled is not None:
            result['BranchEnabled'] = self.branch_enabled

        if self.connection_pool_disabled is not None:
            result['ConnectionPoolDisabled'] = self.connection_pool_disabled

        if self.dbcluster_id is not None:
            result['DBClusterId'] = self.dbcluster_id

        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.page_number is not None:
            result['PageNumber'] = self.page_number

        if self.page_size is not None:
            result['PageSize'] = self.page_size

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.status is not None:
            result['Status'] = self.status

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BranchEnabled') is not None:
            self.branch_enabled = m.get('BranchEnabled')

        if m.get('ConnectionPoolDisabled') is not None:
            self.connection_pool_disabled = m.get('ConnectionPoolDisabled')

        if m.get('DBClusterId') is not None:
            self.dbcluster_id = m.get('DBClusterId')

        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.DescribeDBClusterBranchesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('PageNumber') is not None:
            self.page_number = m.get('PageNumber')

        if m.get('PageSize') is not None:
            self.page_size = m.get('PageSize')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class DescribeDBClusterBranchesResponseBodyItems(DaraModel):
    def __init__(
        self,
        branch_name: str = None,
    ):
        # The branch name. The name and letter case returned by the backend are retained.
        self.branch_name = branch_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.branch_name is not None:
            result['BranchName'] = self.branch_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BranchName') is not None:
            self.branch_name = m.get('BranchName')

        return self

