# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetCrossRegionReplicationTrendsRequest(DaraModel):
    def __init__(
        self,
        backup_region: str = None,
        end_date: str = None,
        start_date: str = None,
        tenant_id: str = None,
    ):
        # The ID of the backup region for the replication task. This parameter is required.
        # 
        # This parameter is required.
        self.backup_region = backup_region
        # The end date of the query. This parameter is required. The format is yyyy-MM-dd. The value must be a valid date. If the end date is the same as the start date, the trend records for that day are queried.
        # 
        # This parameter is required.
        self.end_date = end_date
        # The start date of the query. This parameter is required. The format is yyyy-MM-dd. The value must be a valid date and cannot be later than the end date.
        # 
        # This parameter is required.
        self.start_date = start_date
        # The ID of the tenant to which the replication task belongs. If this parameter is omitted or an empty string is passed, the tenant ID corresponding to the current request identity is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.backup_region is not None:
            result['backupRegion'] = self.backup_region

        if self.end_date is not None:
            result['endDate'] = self.end_date

        if self.start_date is not None:
            result['startDate'] = self.start_date

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupRegion') is not None:
            self.backup_region = m.get('backupRegion')

        if m.get('endDate') is not None:
            self.end_date = m.get('endDate')

        if m.get('startDate') is not None:
            self.start_date = m.get('startDate')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

