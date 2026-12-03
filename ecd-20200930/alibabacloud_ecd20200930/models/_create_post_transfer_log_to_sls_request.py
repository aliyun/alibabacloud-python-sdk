# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreatePostTransferLogToSlsRequest(DaraModel):
    def __init__(
        self,
        existed_project_name: str = None,
        project_name: str = None,
        sls_region_id: str = None,
        ttl: int = None,
    ):
        # The name of the existing Simple Log Service project referenced in the configuration.
        self.existed_project_name = existed_project_name
        # The name of the Simple Log Service project specified in the file transfer log delivery configuration.
        self.project_name = project_name
        # The region ID of the Simple Log Service project that receives file transfer logs.
        self.sls_region_id = sls_region_id
        # The retention period of file transfer logs in Simple Log Service, in days.
        self.ttl = ttl

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.existed_project_name is not None:
            result['ExistedProjectName'] = self.existed_project_name

        if self.project_name is not None:
            result['ProjectName'] = self.project_name

        if self.sls_region_id is not None:
            result['SlsRegionId'] = self.sls_region_id

        if self.ttl is not None:
            result['Ttl'] = self.ttl

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExistedProjectName') is not None:
            self.existed_project_name = m.get('ExistedProjectName')

        if m.get('ProjectName') is not None:
            self.project_name = m.get('ProjectName')

        if m.get('SlsRegionId') is not None:
            self.sls_region_id = m.get('SlsRegionId')

        if m.get('Ttl') is not None:
            self.ttl = m.get('Ttl')

        return self

