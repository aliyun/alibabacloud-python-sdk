# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict, Any

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class ListDataPermissionGranularityRowsResponseBody(DaraModel):
    def __init__(
        self,
        granularity_id: str = None,
        managed_table_name: str = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        rows: List[main_models.ListDataPermissionGranularityRowsResponseBodyRows] = None,
        slots: List[main_models.ListDataPermissionGranularityRowsResponseBodySlots] = None,
        total_count: int = None,
    ):
        # The unique identifier of the permission granularity corresponding to the current query.
        self.granularity_id = granularity_id
        # The full name of the managed authorization table in the current database.
        self.managed_table_name = managed_table_name
        # The actual number of entries per page used in the current paged query.
        self.max_results = max_results
        # The opaque token used to query the next page. An empty string indicates the last page.
        self.next_token = next_token
        # The unique identifier of the request, which is used to associate the request with server logs.
        self.request_id = request_id
        # Each item includes customer_user_id, matched_principals, dimensions, remark, last_request_id, and updated_at_ms.
        self.rows = rows
        # The array of permission dimension definitions for the granularity, including key, label, data_type, and allow_wildcard.
        self.slots = slots
        # The total number of authorization data entries that match the current filter conditions.
        self.total_count = total_count

    def validate(self):
        if self.rows:
            for v1 in self.rows:
                 if v1:
                    v1.validate()
        if self.slots:
            for v1 in self.slots:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.granularity_id is not None:
            result['GranularityId'] = self.granularity_id

        if self.managed_table_name is not None:
            result['ManagedTableName'] = self.managed_table_name

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['Rows'] = []
        if self.rows is not None:
            for k1 in self.rows:
                result['Rows'].append(k1.to_map() if k1 else None)

        result['Slots'] = []
        if self.slots is not None:
            for k1 in self.slots:
                result['Slots'].append(k1.to_map() if k1 else None)

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('GranularityId') is not None:
            self.granularity_id = m.get('GranularityId')

        if m.get('ManagedTableName') is not None:
            self.managed_table_name = m.get('ManagedTableName')

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.rows = []
        if m.get('Rows') is not None:
            for k1 in m.get('Rows'):
                temp_model = main_models.ListDataPermissionGranularityRowsResponseBodyRows()
                self.rows.append(temp_model.from_map(k1))

        self.slots = []
        if m.get('Slots') is not None:
            for k1 in m.get('Slots'):
                temp_model = main_models.ListDataPermissionGranularityRowsResponseBodySlots()
                self.slots.append(temp_model.from_map(k1))

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListDataPermissionGranularityRowsResponseBodySlots(DaraModel):
    def __init__(
        self,
        allow_wildcard: bool = None,
        data_type: str = None,
        key: str = None,
        label: str = None,
    ):
        # Specifies whether to allow the use of * to wildcard all values. This can be enabled only for dimensions of the text type.
        self.allow_wildcard = allow_wildcard
        # The data type of the dimension column. Valid values: text, bigint.
        self.data_type = data_type
        # The name of the dimension column in the managed authorization table.
        self.key = key
        # The Chinese name of the dimension for display purposes.
        self.label = label

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.allow_wildcard is not None:
            result['AllowWildcard'] = self.allow_wildcard

        if self.data_type is not None:
            result['DataType'] = self.data_type

        if self.key is not None:
            result['Key'] = self.key

        if self.label is not None:
            result['Label'] = self.label

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllowWildcard') is not None:
            self.allow_wildcard = m.get('AllowWildcard')

        if m.get('DataType') is not None:
            self.data_type = m.get('DataType')

        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Label') is not None:
            self.label = m.get('Label')

        return self

class ListDataPermissionGranularityRowsResponseBodyRows(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        dimensions: Dict[str, Any] = None,
        last_request_id: str = None,
        matched_principals: List[main_models.ListDataPermissionGranularityRowsResponseBodyRowsMatchedPrincipals] = None,
        remark: str = None,
        updated_at_ms: int = None,
    ):
        # The identifier of the business system user to which the authorization row belongs.
        self.customer_user_id = customer_user_id
        # The dynamic key-value pairs with the dimension code as the key and the dimension authorization value (text or 64-bit integer) as the value.
        self.dimensions = dimensions
        # The request ID when the authorization row was last written.
        self.last_request_id = last_request_id
        # The list of summaries of ADA members that have established identity mappings with the business system user ID.
        self.matched_principals = matched_principals
        # The descriptive text used for display and search positioning, which is not involved in row-level filtering of the data table.
        self.remark = remark
        # The last update time of the authorization row, in the UNIX millisecond timestamp format.
        self.updated_at_ms = updated_at_ms

    def validate(self):
        if self.matched_principals:
            for v1 in self.matched_principals:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.dimensions is not None:
            result['Dimensions'] = self.dimensions

        if self.last_request_id is not None:
            result['LastRequestId'] = self.last_request_id

        result['MatchedPrincipals'] = []
        if self.matched_principals is not None:
            for k1 in self.matched_principals:
                result['MatchedPrincipals'].append(k1.to_map() if k1 else None)

        if self.remark is not None:
            result['Remark'] = self.remark

        if self.updated_at_ms is not None:
            result['UpdatedAtMs'] = self.updated_at_ms

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('Dimensions') is not None:
            self.dimensions = m.get('Dimensions')

        if m.get('LastRequestId') is not None:
            self.last_request_id = m.get('LastRequestId')

        self.matched_principals = []
        if m.get('MatchedPrincipals') is not None:
            for k1 in m.get('MatchedPrincipals'):
                temp_model = main_models.ListDataPermissionGranularityRowsResponseBodyRowsMatchedPrincipals()
                self.matched_principals.append(temp_model.from_map(k1))

        if m.get('Remark') is not None:
            self.remark = m.get('Remark')

        if m.get('UpdatedAtMs') is not None:
            self.updated_at_ms = m.get('UpdatedAtMs')

        return self

class ListDataPermissionGranularityRowsResponseBodyRowsMatchedPrincipals(DaraModel):
    def __init__(
        self,
        display_name: str = None,
        principal_id: str = None,
        principal_type: str = None,
    ):
        # The display name of the member.
        self.display_name = display_name
        # The stable principal_id of the member in ADA.
        self.principal_id = principal_id
        # The principal type of the member. Valid values: User, RamRole.
        self.principal_type = principal_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.principal_id is not None:
            result['PrincipalId'] = self.principal_id

        if self.principal_type is not None:
            result['PrincipalType'] = self.principal_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('PrincipalId') is not None:
            self.principal_id = m.get('PrincipalId')

        if m.get('PrincipalType') is not None:
            self.principal_type = m.get('PrincipalType')

        return self

