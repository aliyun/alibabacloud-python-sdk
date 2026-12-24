# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dlfnext20250310 import models as main_models
from darabonba.model import DaraModel

class SavedQuery(DaraModel):
    def __init__(
        self,
        category_id: str = None,
        created_at: int = None,
        created_by: str = None,
        default_catalog: str = None,
        default_database: str = None,
        id: str = None,
        name: str = None,
        resource: main_models.SavedQueryResource = None,
        sql: str = None,
        type: str = None,
        updated_at: int = None,
        updated_by: str = None,
        version: int = None,
    ):
        # 归属文件夹 ID，首期仅支持空字符串，表示根目录。
        # 
        # This parameter is required.
        self.category_id = category_id
        # 创建时间，Unix epoch 毫秒，由服务端生成，创建后不变。
        # 
        # This parameter is required.
        self.created_at = created_at
        # 创建者阿里云 UID，由服务端从认证身份取得，创建后不变。
        # 
        # This parameter is required.
        self.created_by = created_by
        # 默认 Catalog 名称，沿用 SubmitQuery；非 null 时为 1–128 个 Unicode 字符，不能全为空白，原样保存。更新时改变 Catalog 须同时提交 defaultDatabase 或 null。
        # 
        # This parameter is required.
        self.default_catalog = default_catalog
        # 默认 Database 名称；非 null 时为 1–128 个 Unicode 字符，不能全为空白。defaultCatalog 为 null 时必须为 null。
        # 
        # This parameter is required.
        self.default_database = default_database
        # 脚本 ID，格式为 sq_ 加 32 位小写十六进制 UUID。
        # 
        # This parameter is required.
        self.id = id
        # 脚本名称；去除两端空白后为 1–128 个 Unicode 字符，不能含控制字符，允许重名。
        # 
        # This parameter is required.
        self.name = name
        # DLF 查询资源；提交时必须同时提供 provider、spec。
        # 
        # This parameter is required.
        self.resource = resource
        # SQL 原文，可为空字符串、DDL、DML、多条或未完成 SQL；最多 65536 个 UTF-8 字节。保存时不解析、不执行、不去除空白。
        # 
        # This parameter is required.
        self.sql = sql
        # 脚本类型，固定为 SQL。
        # 
        # This parameter is required.
        self.type = type
        # 最后修改时间，Unix epoch 毫秒，由服务端生成。
        # 
        # This parameter is required.
        self.updated_at = updated_at
        # 最后修改者阿里云 UID，由服务端从认证身份取得。
        # 
        # This parameter is required.
        self.updated_by = updated_by
        # 脚本版本；创建为 1，每次成功更新递增。更新请求携带最近读取或上次更新返回的版本。
        # 
        # This parameter is required.
        self.version = version

    def validate(self):
        if self.resource:
            self.resource.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category_id is not None:
            result['categoryId'] = self.category_id

        if self.created_at is not None:
            result['createdAt'] = self.created_at

        if self.created_by is not None:
            result['createdBy'] = self.created_by

        if self.default_catalog is not None:
            result['defaultCatalog'] = self.default_catalog

        if self.default_database is not None:
            result['defaultDatabase'] = self.default_database

        if self.id is not None:
            result['id'] = self.id

        if self.name is not None:
            result['name'] = self.name

        if self.resource is not None:
            result['resource'] = self.resource.to_map()

        if self.sql is not None:
            result['sql'] = self.sql

        if self.type is not None:
            result['type'] = self.type

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        if self.updated_by is not None:
            result['updatedBy'] = self.updated_by

        if self.version is not None:
            result['version'] = self.version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('categoryId') is not None:
            self.category_id = m.get('categoryId')

        if m.get('createdAt') is not None:
            self.created_at = m.get('createdAt')

        if m.get('createdBy') is not None:
            self.created_by = m.get('createdBy')

        if m.get('defaultCatalog') is not None:
            self.default_catalog = m.get('defaultCatalog')

        if m.get('defaultDatabase') is not None:
            self.default_database = m.get('defaultDatabase')

        if m.get('id') is not None:
            self.id = m.get('id')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('resource') is not None:
            temp_model = main_models.SavedQueryResource()
            self.resource = temp_model.from_map(m.get('resource'))

        if m.get('sql') is not None:
            self.sql = m.get('sql')

        if m.get('type') is not None:
            self.type = m.get('type')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        if m.get('updatedBy') is not None:
            self.updated_by = m.get('updatedBy')

        if m.get('version') is not None:
            self.version = m.get('version')

        return self

