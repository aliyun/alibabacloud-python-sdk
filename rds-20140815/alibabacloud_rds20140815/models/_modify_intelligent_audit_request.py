# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyIntelligentAuditRequest(DaraModel):
    def __init__(
        self,
        audit_retention_days: int = None,
        audit_switch: str = None,
        dbinstance_name: str = None,
        keep_old_audit: bool = None,
        region_id: str = None,
    ):
        # The number of days to retain SQL asset details. If this parameter is omitted, the existing configuration is retained. Default value for the first time: 7.
        self.audit_retention_days = audit_retention_days
        # The SQL asset switch. Valid values:
        # - **enable**: Enables the SQL asset.
        # - **disable**: Disables the SQL asset.
        # 
        # This parameter is required.
        self.audit_switch = audit_switch
        # The instance ID.
        # 
        # This parameter is required.
        self.dbinstance_name = dbinstance_name
        # Specifies whether to retain the legacy SLS SQL asset delivery. If this parameter is omitted, the existing configuration is retained. Default value for the first time: **true**. Valid values:
        # - **true**: Retains the legacy SLS SQL asset delivery.
        # - **false**: Does not retain the legacy SLS SQL asset delivery.
        self.keep_old_audit = keep_old_audit
        # The region ID. You can call the DescribeRegions operation to query the region ID.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audit_retention_days is not None:
            result['AuditRetentionDays'] = self.audit_retention_days

        if self.audit_switch is not None:
            result['AuditSwitch'] = self.audit_switch

        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.keep_old_audit is not None:
            result['KeepOldAudit'] = self.keep_old_audit

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuditRetentionDays') is not None:
            self.audit_retention_days = m.get('AuditRetentionDays')

        if m.get('AuditSwitch') is not None:
            self.audit_switch = m.get('AuditSwitch')

        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('KeepOldAudit') is not None:
            self.keep_old_audit = m.get('KeepOldAudit')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

