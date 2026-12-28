# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class DeleteDataPermissionGranularityRowsRequest(DaraModel):
    def __init__(
        self,
        customer_user_ids: List[str] = None,
        granularity_id: str = None,
        integration_id: str = None,
        rows: List[main_models.DeleteDataPermissionGranularityRowsRequestRows] = None,
    ):
        # Optional. A JSON string array. Clears all authorization data for the specified business system user IDs. You must provide at least one of this parameter and Rows.
        self.customer_user_ids = customer_user_ids
        # Required. The ID of the target permission granularity.
        # 
        # This parameter is required.
        self.granularity_id = granularity_id
        # Optional. If provided, the server additionally verifies the ownership relationship between the permission granularity and the permission integration.
        self.integration_id = integration_id
        # Optional. A JSON array where each item contains customer_user_id and dimensions. You must provide at least one of this parameter and CustomerUserIds.
        self.rows = rows

    def validate(self):
        if self.rows:
            for v1 in self.rows:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_ids is not None:
            result['CustomerUserIds'] = self.customer_user_ids

        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        result['Rows'] = []
        if self.rows is not None:
            for k1 in self.rows:
                result['Rows'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserIds') is not None:
            self.customer_user_ids = m.get('CustomerUserIds')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        self.rows = []
        if m.get('Rows') is not None:
            for k1 in m.get('Rows'):
                temp_model = main_models.DeleteDataPermissionGranularityRowsRequestRows()
                self.rows.append(temp_model.from_map(k1))

        return self

class DeleteDataPermissionGranularityRowsRequestRows(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        dimensions: Dict[str, Any] = None,
    ):
        # Required. The ID of the business system user to whom the authorization record to be deleted belongs. The length is 1 to 256 characters.
        # 
        # This parameter is required.
        self.customer_user_id = customer_user_id
        # Required. The complete permission dimension key-value pairs corresponding to the authorization record to be deleted.
        # 
        # This parameter is required.
        self.dimensions = dimensions

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.dimensions is not None:
            result['Dimensions'] = self.dimensions

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('Dimensions') is not None:
            self.dimensions = m.get('Dimensions')

        return self

