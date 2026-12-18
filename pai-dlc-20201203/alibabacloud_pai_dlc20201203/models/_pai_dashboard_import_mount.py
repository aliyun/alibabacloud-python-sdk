# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PaiDashboardImportMount(DaraModel):
    def __init__(
        self,
        data_source_id: str = None,
        data_source_type: str = None,
        data_source_version: str = None,
        id: str = None,
        mount_path: str = None,
        role_arn: str = None,
        source_sub_path: str = None,
        uri: str = None,
    ):
        # The dataset ID of the current workspace.
        self.data_source_id = data_source_id
        # The storage type.
        self.data_source_type = data_source_type
        # The dataset version.
        self.data_source_version = data_source_version
        # The container mount identifier.
        self.id = id
        # The read-only container path assigned by the platform.
        self.mount_path = mount_path
        # The RAM role ARN used for OSS mounting.
        self.role_arn = role_arn
        # The subdirectory relative to the dataset root directory.
        self.source_sub_path = source_sub_path
        # The direct mount URI of the read-only import directory.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_type is not None:
            result['DataSourceType'] = self.data_source_type

        if self.data_source_version is not None:
            result['DataSourceVersion'] = self.data_source_version

        if self.id is not None:
            result['Id'] = self.id

        if self.mount_path is not None:
            result['MountPath'] = self.mount_path

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        if self.source_sub_path is not None:
            result['SourceSubPath'] = self.source_sub_path

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceType') is not None:
            self.data_source_type = m.get('DataSourceType')

        if m.get('DataSourceVersion') is not None:
            self.data_source_version = m.get('DataSourceVersion')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('MountPath') is not None:
            self.mount_path = m.get('MountPath')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('SourceSubPath') is not None:
            self.source_sub_path = m.get('SourceSubPath')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

