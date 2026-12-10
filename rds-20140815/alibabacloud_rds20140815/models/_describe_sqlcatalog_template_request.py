# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeSQLCatalogTemplateRequest(DaraModel):
    def __init__(
        self,
        dbinstance_id: str = None,
        include_anomaly_evidence: bool = None,
        include_sql: bool = None,
        region_id: str = None,
        template_id: str = None,
    ):
        # The ID of the ApsaraDB RDS instance.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # Specifies whether to return anomaly evidence. Default value: false.
        self.include_anomaly_evidence = include_anomaly_evidence
        # Specifies whether to return the template body. Default value: false. Enable this parameter only when necessary.
        self.include_sql = include_sql
        # The ID of the region where the instance resides. The request uses the ApsaraDB RDS endpoint of this region.
        # 
        # This parameter is required.
        self.region_id = region_id
        # The ID of the SQL template.
        # 
        # This parameter is required.
        self.template_id = template_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.include_anomaly_evidence is not None:
            result['IncludeAnomalyEvidence'] = self.include_anomaly_evidence

        if self.include_sql is not None:
            result['IncludeSQL'] = self.include_sql

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.template_id is not None:
            result['TemplateId'] = self.template_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('IncludeAnomalyEvidence') is not None:
            self.include_anomaly_evidence = m.get('IncludeAnomalyEvidence')

        if m.get('IncludeSQL') is not None:
            self.include_sql = m.get('IncludeSQL')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TemplateId') is not None:
            self.template_id = m.get('TemplateId')

        return self

