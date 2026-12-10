# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateAuditLogExportShrinkRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dbinstance_id: str = None,
        end_time: str = None,
        export_format: str = None,
        fields_shrink: str = None,
        filter_shrink: str = None,
        order_by_shrink: str = None,
        region_id: str = None,
        start_time: str = None,
    ):
        # The idempotency token. The same token for the same instance returns the same export task.
        # 
        # This parameter is required.
        self.client_token = client_token
        # The instance ID.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The end time of the export task. The time must be in RFC 3339 format.
        # 
        # This parameter is required.
        self.end_time = end_time
        # The export format. Valid values: CSV, JSONL, and PARQUET. Default value: CSV.
        self.export_format = export_format
        # The list of fields to export.
        self.fields_shrink = fields_shrink
        # The filter conditions. The conditions must be consistent with those in QueryAuditLogs.
        self.filter_shrink = filter_shrink
        # The list of sorting rules.
        self.order_by_shrink = order_by_shrink
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The start time of the export task. The time must be in RFC 3339 format.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.end_time is not None:
            result['EndTime'] = self.end_time

        if self.export_format is not None:
            result['ExportFormat'] = self.export_format

        if self.fields_shrink is not None:
            result['Fields'] = self.fields_shrink

        if self.filter_shrink is not None:
            result['Filter'] = self.filter_shrink

        if self.order_by_shrink is not None:
            result['OrderBy'] = self.order_by_shrink

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.start_time is not None:
            result['StartTime'] = self.start_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('EndTime') is not None:
            self.end_time = m.get('EndTime')

        if m.get('ExportFormat') is not None:
            self.export_format = m.get('ExportFormat')

        if m.get('Fields') is not None:
            self.fields_shrink = m.get('Fields')

        if m.get('Filter') is not None:
            self.filter_shrink = m.get('Filter')

        if m.get('OrderBy') is not None:
            self.order_by_shrink = m.get('OrderBy')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

