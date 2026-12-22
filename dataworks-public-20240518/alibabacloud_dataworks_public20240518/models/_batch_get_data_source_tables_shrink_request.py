# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class BatchGetDataSourceTablesShrinkRequest(DaraModel):
    def __init__(
        self,
        data_source_id: int = None,
        project_id: int = None,
        resource_group_id: str = None,
        tables_shrink: str = None,
    ):
        # The ID of the data source.
        # 
        # This parameter is required.
        self.data_source_id = data_source_id
        # The ID of the DataWorks workspace. You can click the wrench icon in the upper-right corner of the page to go to the workspace management page and view the ID.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The unique identifier of the resource group.
        # 
        # This parameter is required.
        self.resource_group_id = resource_group_id
        # The table query conditions. Some data source types such as MySQL, Hologres, and MaxCompute support batch queries, with a maximum of 100 tables per batch. Some data source types support only single-table queries.
        self.tables_shrink = tables_shrink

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

        if self.tables_shrink is not None:
            result['Tables'] = self.tables_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('Tables') is not None:
            self.tables_shrink = m.get('Tables')

        return self

