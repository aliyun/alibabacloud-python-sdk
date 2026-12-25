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
        # 智算 CPFS 接入点 ID
        self.access_point_id = access_point_id
        # 数据源 ID，与 Uri、ModelId 三选一
        self.data_source_id = data_source_id
        # 数据源版本
        self.data_source_version = data_source_version
        # 是否启用数据缓存
        self.enable_cache = enable_cache
        # 要挂载的 ModelGallery 模型 ID，使用有权访问的模型最新版本。与 DataSourceId、Uri 三选一；模型挂载仅支持只读访问。
        self.model_id = model_id
        # 挂载访问模式
        self.mount_access = mount_access
        # 工作容器内的绝对挂载路径，RLJob 数据源必填
        # 
        # This parameter is required.
        self.mount_path = mount_path
        # 数据源扩展配置
        self.options = options
        # 访问该数据源使用的 RAM 角色 ARN
        self.role_arn = role_arn
        # 访问数据源使用的角色链 JSON 字符串
        self.role_chain = role_chain
        # 数据源 URI，与 DataSourceId、ModelId 三选一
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

