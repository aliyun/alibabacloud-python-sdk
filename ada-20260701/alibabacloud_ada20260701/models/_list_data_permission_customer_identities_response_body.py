# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class ListDataPermissionCustomerIdentitiesResponseBody(DaraModel):
    def __init__(
        self,
        items: List[main_models.ListDataPermissionCustomerIdentitiesResponseBodyItems] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        summary: main_models.ListDataPermissionCustomerIdentitiesResponseBodySummary = None,
    ):
        # The array of member identity mappings and the number of authorized tables.
        self.items = items
        # The actual number of entries per paging used for this paged query.
        self.max_results = max_results
        # The opaque token used to query the next page. An empty string indicates the last page.
        self.next_token = next_token
        # The unique identifier of the request, used to correlate client requests with server logs.
        self.request_id = request_id
        # Includes TotalCount, MappedCount, and UnmappedCount.
        self.summary = summary

    def validate(self):
        if self.items:
            for v1 in self.items:
                 if v1:
                    v1.validate()
        if self.summary:
            self.summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Items'] = []
        if self.items is not None:
            for k1 in self.items:
                result['Items'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.summary is not None:
            result['Summary'] = self.summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.items = []
        if m.get('Items') is not None:
            for k1 in m.get('Items'):
                temp_model = main_models.ListDataPermissionCustomerIdentitiesResponseBodyItems()
                self.items.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Summary') is not None:
            temp_model = main_models.ListDataPermissionCustomerIdentitiesResponseBodySummary()
            self.summary = temp_model.from_map(m.get('Summary'))

        return self

class ListDataPermissionCustomerIdentitiesResponseBodySummary(DaraModel):
    def __init__(
        self,
        mapped_count: int = None,
        total_count: int = None,
        unmapped_count: int = None,
    ):
        # The number of members bound to a business system user ID under the current filter scope.
        self.mapped_count = mapped_count
        # The total number of members under the current filter scope.
        self.total_count = total_count
        # The number of members not bound to a business system user ID under the current filter scope.
        self.unmapped_count = unmapped_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.mapped_count is not None:
            result['MappedCount'] = self.mapped_count

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        if self.unmapped_count is not None:
            result['UnmappedCount'] = self.unmapped_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MappedCount') is not None:
            self.mapped_count = m.get('MappedCount')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        if m.get('UnmappedCount') is not None:
            self.unmapped_count = m.get('UnmappedCount')

        return self

class ListDataPermissionCustomerIdentitiesResponseBodyItems(DaraModel):
    def __init__(
        self,
        authorized_table_count: int = None,
        customer_user_id: str = None,
        department_names: List[str] = None,
        display_name: str = None,
        email: str = None,
        employee_id: str = None,
        engine_user: str = None,
        principal_id: str = None,
        principal_type: str = None,
        revision: int = None,
        user_source_bindings: List[main_models.ListDataPermissionCustomerIdentitiesResponseBodyItemsUserSourceBindings] = None,
        user_source_id: str = None,
    ):
        # The number of controlled tables that the member has been authorized to access in the current database.
        self.authorized_table_count = authorized_table_count
        # The business system user ID bound to the member under the currently selected business identity system. An empty string is returned if it is not bound.
        self.customer_user_id = customer_user_id
        # The list of names of the departments to which the member belongs.
        self.department_names = department_names
        # The display name of the member.
        self.display_name = display_name
        # The corporate email associated with the member. An empty string is returned if it is not configured.
        self.email = email
        # The corporate employee ID associated with the member. An empty string is returned if it is not configured.
        self.employee_id = employee_id
        # The name of the execution account corresponding to the member in the current database. An empty string is returned if it is not configured.
        self.engine_user = engine_user
        # The stable principal_id of the member in ADA.
        self.principal_id = principal_id
        # The principal type of the member. Valid values: User and RamRole.
        self.principal_type = principal_type
        # The revision number of the mapping record of the member under the current business identity system. The value is 0 if it is not bound.
        self.revision = revision
        # The list of binding details of the member under all business identity systems in the current database.
        self.user_source_bindings = user_source_bindings
        # The ID of the business identity system corresponding to the current query.
        self.user_source_id = user_source_id

    def validate(self):
        if self.user_source_bindings:
            for v1 in self.user_source_bindings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorized_table_count is not None:
            result['AuthorizedTableCount'] = self.authorized_table_count

        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.department_names is not None:
            result['DepartmentNames'] = self.department_names

        if self.display_name is not None:
            result['DisplayName'] = self.display_name

        if self.email is not None:
            result['Email'] = self.email

        if self.employee_id is not None:
            result['EmployeeId'] = self.employee_id

        if self.engine_user is not None:
            result['EngineUser'] = self.engine_user

        if self.principal_id is not None:
            result['PrincipalId'] = self.principal_id

        if self.principal_type is not None:
            result['PrincipalType'] = self.principal_type

        if self.revision is not None:
            result['Revision'] = self.revision

        result['UserSourceBindings'] = []
        if self.user_source_bindings is not None:
            for k1 in self.user_source_bindings:
                result['UserSourceBindings'].append(k1.to_map() if k1 else None)

        if self.user_source_id is not None:
            result['UserSourceId'] = self.user_source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizedTableCount') is not None:
            self.authorized_table_count = m.get('AuthorizedTableCount')

        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('DepartmentNames') is not None:
            self.department_names = m.get('DepartmentNames')

        if m.get('DisplayName') is not None:
            self.display_name = m.get('DisplayName')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('EmployeeId') is not None:
            self.employee_id = m.get('EmployeeId')

        if m.get('EngineUser') is not None:
            self.engine_user = m.get('EngineUser')

        if m.get('PrincipalId') is not None:
            self.principal_id = m.get('PrincipalId')

        if m.get('PrincipalType') is not None:
            self.principal_type = m.get('PrincipalType')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        self.user_source_bindings = []
        if m.get('UserSourceBindings') is not None:
            for k1 in m.get('UserSourceBindings'):
                temp_model = main_models.ListDataPermissionCustomerIdentitiesResponseBodyItemsUserSourceBindings()
                self.user_source_bindings.append(temp_model.from_map(k1))

        if m.get('UserSourceId') is not None:
            self.user_source_id = m.get('UserSourceId')

        return self

class ListDataPermissionCustomerIdentitiesResponseBodyItemsUserSourceBindings(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        revision: int = None,
        user_source_id: str = None,
        user_source_name: str = None,
    ):
        # The business system user ID bound to the member under this business identity system.
        self.customer_user_id = customer_user_id
        # The incrementing revision number of this identity mapping record.
        self.revision = revision
        # The unique identifier of the business identity system.
        self.user_source_id = user_source_id
        # The display name of the business identity system.
        self.user_source_name = user_source_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.revision is not None:
            result['Revision'] = self.revision

        if self.user_source_id is not None:
            result['UserSourceId'] = self.user_source_id

        if self.user_source_name is not None:
            result['UserSourceName'] = self.user_source_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('Revision') is not None:
            self.revision = m.get('Revision')

        if m.get('UserSourceId') is not None:
            self.user_source_id = m.get('UserSourceId')

        if m.get('UserSourceName') is not None:
            self.user_source_name = m.get('UserSourceName')

        return self

