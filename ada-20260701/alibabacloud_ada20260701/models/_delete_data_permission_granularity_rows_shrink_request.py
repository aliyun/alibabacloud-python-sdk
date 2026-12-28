# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DeleteDataPermissionGranularityRowsShrinkRequest(DaraModel):
    def __init__(
        self,
        customer_user_ids_shrink: str = None,
        granularity_id: str = None,
        integration_id: str = None,
        rows_shrink: str = None,
    ):
        # Optional. A JSON string array. Clears all authorization data for the specified business system user IDs. You must provide at least one of this parameter and Rows.
        self.customer_user_ids_shrink = customer_user_ids_shrink
        # Required. The ID of the target permission granularity.
        # 
        # This parameter is required.
        self.granularity_id = granularity_id
        # Optional. If provided, the server additionally verifies the ownership relationship between the permission granularity and the permission integration.
        self.integration_id = integration_id
        # Optional. A JSON array where each item contains customer_user_id and dimensions. You must provide at least one of this parameter and CustomerUserIds.
        self.rows_shrink = rows_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_ids_shrink is not None:
            result['CustomerUserIds'] = self.customer_user_ids_shrink

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        if self.rows_shrink is not None:
            result['Rows'] = self.rows_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserIds') is not None:
            self.customer_user_ids_shrink = m.get('CustomerUserIds')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        if m.get('Rows') is not None:
            self.rows_shrink = m.get('Rows')

        return self

