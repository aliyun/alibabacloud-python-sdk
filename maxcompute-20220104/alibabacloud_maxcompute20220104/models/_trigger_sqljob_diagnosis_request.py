# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TriggerSQLJobDiagnosisRequest(DaraModel):
    def __init__(
        self,
        instance_id: str = None,
        project_name: str = None,
        region: str = None,
        tenant_id: str = None,
    ):
        # The ID of the SQL job instance.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The name of the MaxCompute project to which the job instance belongs.
        # 
        # This parameter is required.
        self.project_name = project_name
        # The region ID. If omitted, the region of the current request is used.
        self.region = region
        # The tenant ID. If omitted, the tenant to which the current request belongs is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.instance_id is not None:
            result['instanceId'] = self.instance_id

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('instanceId') is not None:
            self.instance_id = m.get('instanceId')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

