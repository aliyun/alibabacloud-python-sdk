# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class StopPostUserAuditLogRequest(DaraModel):
    def __init__(
        self,
        sls_region_id: str = None,
    ):
        # The region ID of Simple Log Service (SLS) used for user audit log delivery.
        # 
        # This parameter is required.
        self.sls_region_id = sls_region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.sls_region_id is not None:
            result['SlsRegionId'] = self.sls_region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('SlsRegionId') is not None:
            self.sls_region_id = m.get('SlsRegionId')

        return self

