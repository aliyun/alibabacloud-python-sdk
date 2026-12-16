# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PaiDashboardImportMountInput(DaraModel):
    def __init__(
        self,
        data_source_id: str = None,
        data_source_version: str = None,
        id: str = None,
        source_sub_path: str = None,
    ):
        # The dataset ID of the current workspace.
        # 
        # This parameter is required.
        self.data_source_id = data_source_id
        # The dataset version.
        self.data_source_version = data_source_version
        # A 12-character lowercase hexadecimal string. It can be omitted. Use a new identifier when changing the dataset, version, or subdirectory.
        self.id = id
        # If omitted, the entire dataset directory is mounted.
        self.source_sub_path = source_sub_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_version is not None:
            result['DataSourceVersion'] = self.data_source_version

        if self.id is not None:
            result['Id'] = self.id

        if self.source_sub_path is not None:
            result['SourceSubPath'] = self.source_sub_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceVersion') is not None:
            self.data_source_version = m.get('DataSourceVersion')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('SourceSubPath') is not None:
            self.source_sub_path = m.get('SourceSubPath')

        return self

