# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_rds20140815 import models as main_models
from darabonba.model import DaraModel

class CreateAuditLogExportRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dbinstance_id: str = None,
        end_time: str = None,
        export_format: str = None,
        fields: List[str] = None,
        filter: main_models.CreateAuditLogExportRequestFilter = None,
        order_by: List[main_models.CreateAuditLogExportRequestOrderBy] = None,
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
        self.fields = fields
        # The filter conditions. The conditions must be consistent with those in QueryAuditLogs.
        self.filter = filter
        # The list of sorting rules.
        self.order_by = order_by
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The start time of the export task. The time must be in RFC 3339 format.
        # 
        # This parameter is required.
        self.start_time = start_time

    def validate(self):
        if self.filter:
            self.filter.validate()
        if self.order_by:
            for v1 in self.order_by:
                 if v1:
                    v1.validate()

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

        if self.fields is not None:
            result['Fields'] = self.fields

        if self.filter is not None:
            result['Filter'] = self.filter.to_map()

        result['OrderBy'] = []
        if self.order_by is not None:
            for k1 in self.order_by:
                result['OrderBy'].append(k1.to_map() if k1 else None)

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
            self.fields = m.get('Fields')

        if m.get('Filter') is not None:
            temp_model = main_models.CreateAuditLogExportRequestFilter()
            self.filter = temp_model.from_map(m.get('Filter'))

        self.order_by = []
        if m.get('OrderBy') is not None:
            for k1 in m.get('OrderBy'):
                temp_model = main_models.CreateAuditLogExportRequestOrderBy()
                self.order_by.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('StartTime') is not None:
            self.start_time = m.get('StartTime')

        return self

class CreateAuditLogExportRequestOrderBy(DaraModel):
    def __init__(
        self,
        direction: str = None,
        field: str = None,
    ):
        # The sort direction. Valid values: ASC and DESC. The value must be consistent with the sort fields allowed by the current operation.
        self.direction = direction
        # The field name allowed by the current schema. This field is not used for logical filter operators.
        self.field = field

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.direction is not None:
            result['Direction'] = self.direction

        if self.field is not None:
            result['Field'] = self.field

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('Field') is not None:
            self.field = m.get('Field')

        return self

class CreateAuditLogExportRequestFilter(DaraModel):
    def __init__(
        self,
        field: str = None,
        filters: List[main_models.CreateAuditLogExportRequestFilterFilters] = None,
        operator: str = None,
        value: str = None,
        values: List[str] = None,
    ):
        # The field name allowed by the current schema. This field is not used for logical filter operators.
        self.field = field
        # The one-level scalar subconditions for AND, OR, and NOT.
        self.filters = filters
        # The filter operator. Use the SupportedOperators for the field in the current schema. Logical conditions support only one level of scalar subconditions.
        self.operator = operator
        # The value used for single-value filtering, encoded as a string based on the field type. This parameter is not used for IN, NOT_IN, or BETWEEN.
        self.value = value
        # The list of values for IN, NOT_IN, or BETWEEN. For BETWEEN, two boundary values are used.
        self.values = values

    def validate(self):
        if self.filters:
            for v1 in self.filters:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field is not None:
            result['Field'] = self.field

        result['Filters'] = []
        if self.filters is not None:
            for k1 in self.filters:
                result['Filters'].append(k1.to_map() if k1 else None)

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        if self.values is not None:
            result['Values'] = self.values

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Field') is not None:
            self.field = m.get('Field')

        self.filters = []
        if m.get('Filters') is not None:
            for k1 in m.get('Filters'):
                temp_model = main_models.CreateAuditLogExportRequestFilterFilters()
                self.filters.append(temp_model.from_map(k1))

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        if m.get('Values') is not None:
            self.values = m.get('Values')

        return self

class CreateAuditLogExportRequestFilterFilters(DaraModel):
    def __init__(
        self,
        field: str = None,
        operator: str = None,
        value: str = None,
    ):
        # The field name allowed by the current schema. This field is not used for logical filter operators.
        self.field = field
        # The filter operator. Use the SupportedOperators for the field in the current schema. Logical conditions support only one level of scalar subconditions.
        self.operator = operator
        # The value used for single-value filtering, encoded as a string based on the field type. This parameter is not used for IN, NOT_IN, or BETWEEN.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.field is not None:
            result['Field'] = self.field

        if self.operator is not None:
            result['Operator'] = self.operator

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Field') is not None:
            self.field = m.get('Field')

        if m.get('Operator') is not None:
            self.operator = m.get('Operator')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

