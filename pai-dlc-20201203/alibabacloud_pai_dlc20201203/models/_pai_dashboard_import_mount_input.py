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
        role_arn: str = None,
        source_sub_path: str = None,
        uri: str = None,
    ):
        # This parameter is mutually exclusive with Uri.
        self.data_source_id = data_source_id
        # This parameter applies only to DataSourceId.
        self.data_source_version = data_source_version
        # The 12-character lowercase hexadecimal string. This parameter is optional. Use a new identifier when you change the source, version, subdirectory, or role.
        self.id = id
        # This parameter applies only to OSS dataset IDs or oss:// inline mount addresses. Specify an authorized role within the same account. This parameter is required if the workspace policy requires you to specify a role.
        self.role_arn = role_arn
        # This parameter applies only to DataSourceId. If this parameter is omitted, the entire dataset directory is mounted.
        self.source_sub_path = source_sub_path
        # This parameter is mutually exclusive with DataSourceId. Supported URI schemes include nas://, oss://, cpfs://, and bmcpfs://. Include the directory in the URI. Do not include keys, signatures, or query parameters.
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

        if self.data_source_version is not None:
            result['DataSourceVersion'] = self.data_source_version

        if self.id is not None:
            result['Id'] = self.id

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

        if m.get('DataSourceVersion') is not None:
            self.data_source_version = m.get('DataSourceVersion')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('SourceSubPath') is not None:
            self.source_sub_path = m.get('SourceSubPath')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

