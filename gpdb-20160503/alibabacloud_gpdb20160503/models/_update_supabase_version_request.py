# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateSupabaseVersionRequest(DaraModel):
    def __init__(
        self,
        enable_multi_tenant: bool = None,
        minor_version: str = None,
        project_id: str = None,
        region_id: str = None,
    ):
        # Specifies whether to enable schema multi-tenant mode. Set the value to true to enable multi-tenant mode for an existing single-tenant instance. If you do not specify this parameter, the original version upgrade behavior is retained. Multi-tenant mode cannot be disabled for instances where it is already enabled.
        self.enable_multi_tenant = enable_multi_tenant
        # The target minor version. You can query the supported upgrade versions for the current project by calling GetSupabaseUpdateVersion.
        self.minor_version = minor_version
        # The ID of the Supabase project.
        # 
        # This parameter is required.
        self.project_id = project_id
        # The region ID. It specifies the region for the query or operation.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.enable_multi_tenant is not None:
            result['EnableMultiTenant'] = self.enable_multi_tenant

        if self.minor_version is not None:
            result['MinorVersion'] = self.minor_version

        if self.project_id is not None:
            result['ProjectId'] = self.project_id

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('EnableMultiTenant') is not None:
            self.enable_multi_tenant = m.get('EnableMultiTenant')

        if m.get('MinorVersion') is not None:
            self.minor_version = m.get('MinorVersion')

        if m.get('ProjectId') is not None:
            self.project_id = m.get('ProjectId')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

