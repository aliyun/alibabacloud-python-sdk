# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateCrossRegionReplicationRequest(DaraModel):
    def __init__(
        self,
        backup_region: str = None,
        project_name: str = None,
        region: str = None,
        tenant_id: str = None,
    ):
        # The backup region ID. This parameter is required. Select an available destination region for the project.
        # 
        # This parameter is required.
        self.backup_region = backup_region
        # The name of the MaxCompute project that serves as the replication source. This parameter is required.
        # 
        # This parameter is required.
        self.project_name = project_name
        # The source region ID. This parameter is optional. The server preferentially uses the region where the default quota of the source project is located. If the project does not return this region, this parameter is used. If this parameter is also left empty, the region of the current request is used.
        self.region = region
        # The tenant ID. This parameter is optional. The server determines the tenant based on the caller identity. Specifying this parameter does not change the tenant to which the task belongs.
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

        if self.project_name is not None:
            result['projectName'] = self.project_name

        if self.region is not None:
            result['region'] = self.region

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('backupRegion') is not None:
            self.backup_region = m.get('backupRegion')

        if m.get('projectName') is not None:
            self.project_name = m.get('projectName')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

