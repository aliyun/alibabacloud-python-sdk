# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from darabonba.model import DaraModel

class LanceTableTask(DaraModel):
    def __init__(
        self,
        branch: str = None,
        catalog_id: str = None,
        compact_enabled: bool = None,
        config: Dict[str, str] = None,
        config_version: int = None,
        deployment_id: str = None,
        due: bool = None,
        index_enabled: bool = None,
        interval_seconds: int = None,
        namespace_name: str = None,
        next_run_at: int = None,
        status: str = None,
        table_name: str = None,
        table_uri: str = None,
        updated_at: int = None,
    ):
        self.branch = branch
        self.catalog_id = catalog_id
        self.compact_enabled = compact_enabled
        # JSON object，键和值均为字符串；未配置时返回空对象 {}。
        self.config = config
        self.config_version = config_version
        self.deployment_id = deployment_id
        self.due = due
        self.index_enabled = index_enabled
        self.interval_seconds = interval_seconds
        self.namespace_name = namespace_name
        self.next_run_at = next_run_at
        self.status = status
        self.table_name = table_name
        self.table_uri = table_uri
        self.updated_at = updated_at

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.branch is not None:
            result['branch'] = self.branch

        if self.catalog_id is not None:
            result['catalogId'] = self.catalog_id

        if self.compact_enabled is not None:
            result['compactEnabled'] = self.compact_enabled

        if self.config is not None:
            result['config'] = self.config

        if self.config_version is not None:
            result['configVersion'] = self.config_version

        if self.deployment_id is not None:
            result['deploymentId'] = self.deployment_id

        if self.due is not None:
            result['due'] = self.due

        if self.index_enabled is not None:
            result['indexEnabled'] = self.index_enabled

        if self.interval_seconds is not None:
            result['intervalSeconds'] = self.interval_seconds

        if self.namespace_name is not None:
            result['namespaceName'] = self.namespace_name

        if self.next_run_at is not None:
            result['nextRunAt'] = self.next_run_at

        if self.status is not None:
            result['status'] = self.status

        if self.table_name is not None:
            result['tableName'] = self.table_name

        if self.table_uri is not None:
            result['tableUri'] = self.table_uri

        if self.updated_at is not None:
            result['updatedAt'] = self.updated_at

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('branch') is not None:
            self.branch = m.get('branch')

        if m.get('catalogId') is not None:
            self.catalog_id = m.get('catalogId')

        if m.get('compactEnabled') is not None:
            self.compact_enabled = m.get('compactEnabled')

        if m.get('config') is not None:
            self.config = m.get('config')

        if m.get('configVersion') is not None:
            self.config_version = m.get('configVersion')

        if m.get('deploymentId') is not None:
            self.deployment_id = m.get('deploymentId')

        if m.get('due') is not None:
            self.due = m.get('due')

        if m.get('indexEnabled') is not None:
            self.index_enabled = m.get('indexEnabled')

        if m.get('intervalSeconds') is not None:
            self.interval_seconds = m.get('intervalSeconds')

        if m.get('namespaceName') is not None:
            self.namespace_name = m.get('namespaceName')

        if m.get('nextRunAt') is not None:
            self.next_run_at = m.get('nextRunAt')

        if m.get('status') is not None:
            self.status = m.get('status')

        if m.get('tableName') is not None:
            self.table_name = m.get('tableName')

        if m.get('tableUri') is not None:
            self.table_uri = m.get('tableUri')

        if m.get('updatedAt') is not None:
            self.updated_at = m.get('updatedAt')

        return self

