# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ReplaceDataPermissionUserGranularityRowsShrinkRequest(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        granularity_id: str = None,
        integration_id: str = None,
        rows_shrink: str = None,
    ):
        # Required. The ID of the business system user whose authorization data is to be overwritten.
        # 
        # This parameter is required.
        self.customer_user_id = customer_user_id
        # Required. The ID of the target permission granularity.
        # 
        # This parameter is required.
        self.granularity_id = granularity_id
        # Optional. If specified, additionally verifies the ownership relationship between the permission granularity and the permission integration.
        self.integration_id = integration_id
        # Required. A JSON array that supports 0 to 2,000 rows per request. Each item contains dimensions (a key-value object for each permission dimension) and an optional remark. Passing an empty array clears all authorizations for the user at this granularity.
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
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        if self.rows_shrink is not None:
            result['Rows'] = self.rows_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        if m.get('Rows') is not None:
            self.rows_shrink = m.get('Rows')

        return self

