# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyIntelligentAuditResponseBody(DaraModel):
    def __init__(
        self,
        audit_retention_days: int = None,
        audit_status: str = None,
        dbinstance_name: str = None,
        keep_old_audit: bool = None,
        request_id: str = None,
        task_id: int = None,
    ):
        # The number of days for which audit details are retained.
        self.audit_retention_days = audit_retention_days
        # The status of the SQL analysis task. After the current API operation delivers an asynchronous task, PENDING is returned.
        self.audit_status = audit_status
        # The instance ID.
        self.dbinstance_name = dbinstance_name
        # Indicates whether the legacy Simple Log Service (SLS) audit log delivery is retained.
        self.keep_old_audit = keep_old_audit
        # The request ID.
        self.request_id = request_id
        # The task ID.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_retention_days is not None:
            result['AuditRetentionDays'] = self.audit_retention_days

        if self.audit_status is not None:
            result['AuditStatus'] = self.audit_status

        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.keep_old_audit is not None:
            result['KeepOldAudit'] = self.keep_old_audit

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditRetentionDays') is not None:
            self.audit_retention_days = m.get('AuditRetentionDays')

        if m.get('AuditStatus') is not None:
            self.audit_status = m.get('AuditStatus')

        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('KeepOldAudit') is not None:
            self.keep_old_audit = m.get('KeepOldAudit')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

