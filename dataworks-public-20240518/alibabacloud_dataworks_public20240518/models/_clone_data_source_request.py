# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CloneDataSourceRequest(DaraModel):
    def __init__(
        self,
        clone_data_source_name: str = None,
        id: int = None,
    ):
        # The name of the new data source. The name can contain letters, digits, and underscores (_), must start with a letter, and can be up to 60 characters in length. The name must be unique within the workspace and environment of the source data source.
        # 
        # This parameter is required.
        self.clone_data_source_name = clone_data_source_name
        # The ID of the data source to clone. Call the [ListDataSources](https://api.aliyun.com/document/dataworks-public/2024-05-18/ListDataSources) operation and select the data source ID for the corresponding environment from `PagingInfo.DataSources[].DataSource[].Id`.
        # 
        # This parameter is required.
        self.id = id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clone_data_source_name is not None:
            result['CloneDataSourceName'] = self.clone_data_source_name

        if self.id is not None:
            result['Id'] = self.id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloneDataSourceName') is not None:
            self.clone_data_source_name = m.get('CloneDataSourceName')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        return self

