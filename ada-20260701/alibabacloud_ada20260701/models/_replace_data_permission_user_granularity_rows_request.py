# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class ReplaceDataPermissionUserGranularityRowsRequest(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        granularity_id: str = None,
        integration_id: str = None,
        rows: List[main_models.ReplaceDataPermissionUserGranularityRowsRequestRows] = None,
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
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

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
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        self.rows = []
        if m.get('Rows') is not None:
            for k1 in m.get('Rows'):
                temp_model = main_models.ReplaceDataPermissionUserGranularityRowsRequestRows()
                self.rows.append(temp_model.from_map(k1))

        return self

class ReplaceDataPermissionUserGranularityRowsRequestRows(DaraModel):
    def __init__(
        self,
        dimensions: Dict[str, Any] = None,
        remark: str = None,
    ):
        # Required. Contains all permission dimension codes for the permission granularity and the corresponding authorization values. Text and 64-bit integers are supported.
        # 
        # This parameter is required.
        self.dimensions = dimensions
        # Optional. Used for list display and search. It is not used for permission filtering. Maximum length: 256 characters.
        self.remark = remark

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.dimensions is not None:
            result['Dimensions'] = self.dimensions

        if self.remark is not None:
            result['Remark'] = self.remark

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Dimensions') is not None:
            self.dimensions = m.get('Dimensions')

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        return self

