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
        # 与 Uri 二选一。
        self.data_source_id = data_source_id
        # 仅适用于 DataSourceId。
        self.data_source_version = data_source_version
        # 12 位小写十六进制字符串。可省略，更换来源、版本、子目录或角色时使用新标识。
        self.id = id
        # 仅适用于 OSS 数据集 ID 或 oss:// 直挂地址。请指定同一账号下已授权的角色。工作空间策略要求指定角色时必填。
        self.role_arn = role_arn
        # 仅适用于 DataSourceId。省略时挂载整个数据集目录。
        self.source_sub_path = source_sub_path
        # 与 DataSourceId 二选一。支持 nas://、oss://、cpfs:// 和 bmcpfs://。将目录写在 URI 中，勿包含密钥、签名或查询参数。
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

