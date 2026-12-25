# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CmsV1MigrationAdmission(DaraModel):
    def __init__(
        self,
        new_migration_allowed: bool = None,
        policy_revision: str = None,
        reason: str = None,
    ):
        # 对当前目标主账号实时判断的新迁移资格；不替代 RAM、账号归属与 Workspace 校验。
        self.new_migration_allowed = new_migration_allowed
        # 规范化策略的摘要，不包含 UID 名单，也不是授权凭据。
        self.policy_revision = policy_revision
        # CMSV1_MIGRATION_NOT_ADMITTED 表示未放行；CMSV1_MIGRATION_POLICY_UNAVAILABLE 表示策略不可用。历史仍可查询。
        self.reason = reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.new_migration_allowed is not None:
            result['newMigrationAllowed'] = self.new_migration_allowed

        if self.policy_revision is not None:
            result['policyRevision'] = self.policy_revision

        if self.reason is not None:
            result['reason'] = self.reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('newMigrationAllowed') is not None:
            self.new_migration_allowed = m.get('newMigrationAllowed')

        if m.get('policyRevision') is not None:
            self.policy_revision = m.get('policyRevision')

        if m.get('reason') is not None:
            self.reason = m.get('reason')

        return self

