# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpsertDataPermissionGranularityRowsShrinkRequest(DaraModel):
    def __init__(
        self,
        granularity_id: str = None,
        integration_id: str = None,
        rows_shrink: str = None,
    ):
        # The ID of the target permission granularity. This parameter is required.
        # 
        # This parameter is required.
        self.granularity_id = granularity_id
        # The ID of the permission integration. This parameter is optional. If specified, the server additionally verifies the ownership relationship between the permission granularity and the permission integration.
        self.integration_id = integration_id
        # The JSON array of authorization data rows to be written. This parameter is required. A single request supports 1 to 1,000 rows. Each item includes the customer user ID, dimensions (the key-value object for permission dimensions), and an optional remark.
        # 
        # This parameter is required.
        self.rows_shrink = rows_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        if self.rows_shrink is not None:
            result['Rows'] = self.rows_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        if m.get('Rows') is not None:
            self.rows_shrink = m.get('Rows')

        return self

