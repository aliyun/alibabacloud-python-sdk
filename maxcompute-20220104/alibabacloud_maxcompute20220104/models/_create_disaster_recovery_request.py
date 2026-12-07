# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateDisasterRecoveryRequest(DaraModel):
    def __init__(
        self,
        project_name: str = None,
        region: str = None,
        tenant_id: str = None,
    ):
        # The name of the MaxCompute project for which zone-disaster recovery is to be enabled. This parameter is required.
        # 
        # This parameter is required.
        self.project_name = project_name
        # The ID of the region where the project resides. The server preferentially uses the region of the default quota of the project. If the project does not return this region, you must specify this parameter.
        self.region = region
        # The ID of the tenant to which the project belongs. If this parameter is omitted or an empty string is passed, the tenant ID corresponding to the current request identity is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

