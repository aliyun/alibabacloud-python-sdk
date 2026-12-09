# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RLJobDataSourceConfig(DaraModel):
    def __init__(
        self,
        access_point_id: str = None,
        data_source_id: str = None,
        data_source_version: str = None,
        enable_cache: bool = None,
        model_id: str = None,
        mount_access: str = None,
        mount_path: str = None,
        options: str = None,
        role_arn: str = None,
        role_chain: str = None,
        uri: str = None,
    ):
        # The AI computing CPFS access point ID.
        self.access_point_id = access_point_id
        # The datasource ID. You must specify one of DataSourceId, Uri, or ModelId.
        self.data_source_id = data_source_id
        # The datasource version.
        self.data_source_version = data_source_version
        # Specifies whether to enable data caching.
        self.enable_cache = enable_cache
        # The ModelGallery model ID to mount. The latest version of the model that you have access to is used. You must specify one of DataSourceId, Uri, or ModelId. Model mounting supports read-only access only.
        self.model_id = model_id
        # The mount access mode.
        self.mount_access = mount_access
        # The absolute mount path in the worker container. This parameter is required for RLJob datasources.
        # 
        # This parameter is required.
        self.mount_path = mount_path
        # The extended datasource configuration.
        self.options = options
        # The ARN of the RAM role used to access the datasource.
        self.role_arn = role_arn
        # The JSON string of the role chain used to access the datasource.
        self.role_chain = role_chain
        # The datasource URI. You must specify one of DataSourceId, Uri, or ModelId.
        self.uri = uri

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_id is not None:
            result['AccessPointId'] = self.access_point_id

        if self.data_source_id is not None:
            result['DataSourceId'] = self.data_source_id

        if self.data_source_version is not None:
            result['DataSourceVersion'] = self.data_source_version

        if self.enable_cache is not None:
            result['EnableCache'] = self.enable_cache

        if self.model_id is not None:
            result['ModelId'] = self.model_id

        if self.mount_access is not None:
            result['MountAccess'] = self.mount_access

        if self.mount_path is not None:
            result['MountPath'] = self.mount_path

        if self.options is not None:
            result['Options'] = self.options

        if self.role_arn is not None:
            result['RoleArn'] = self.role_arn

        if self.role_chain is not None:
            result['RoleChain'] = self.role_chain

        if self.uri is not None:
            result['Uri'] = self.uri

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessPointId') is not None:
            self.access_point_id = m.get('AccessPointId')

        if m.get('DataSourceId') is not None:
            self.data_source_id = m.get('DataSourceId')

        if m.get('DataSourceVersion') is not None:
            self.data_source_version = m.get('DataSourceVersion')

        if m.get('EnableCache') is not None:
            self.enable_cache = m.get('EnableCache')

        if m.get('ModelId') is not None:
            self.model_id = m.get('ModelId')

        if m.get('MountAccess') is not None:
            self.mount_access = m.get('MountAccess')

        if m.get('MountPath') is not None:
            self.mount_path = m.get('MountPath')

        if m.get('Options') is not None:
            self.options = m.get('Options')

        if m.get('RoleArn') is not None:
            self.role_arn = m.get('RoleArn')

        if m.get('RoleChain') is not None:
            self.role_chain = m.get('RoleChain')

        if m.get('Uri') is not None:
            self.uri = m.get('Uri')

        return self

