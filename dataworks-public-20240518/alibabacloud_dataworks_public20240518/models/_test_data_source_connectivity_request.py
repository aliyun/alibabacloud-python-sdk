# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TestDataSourceConnectivityRequest(DaraModel):
    def __init__(
        self,
        data_source_id: int = None,
        project_id: int = None,
        resource_group_id: str = None,
    ):
        # The ID of the data source to be tested. Call [ListDataSources](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListDataSources) and select the data source ID for the corresponding environment from PagingInfo.DataSources[].DataSource[].Id.
        # 
        # This parameter is required.
        self.data_source_id = data_source_id
        # The ID of the DataWorks workspace where the connectivity test is performed.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The ID of the resource group on which the connectivity test is performed. Select a resource group available to the workspace specified by ProjectId.
        # 
        # This parameter is required.
        self.resource_group_id = resource_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        return self

