# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_ada20260701 import models as main_models
from darabonba.model import DaraModel

class BatchSaveDataPermissionCustomerIdentitiesRequest(DaraModel):
    def __init__(
        self,
        bindings: List[main_models.BatchSaveDataPermissionCustomerIdentitiesRequestBindings] = None,
        connector_id: str = None,
        integration_id: str = None,
        user_source_id: str = None,
    ):
        # The identity mapping list. This parameter is required and must be a JSON array containing 1 to 500 items. Each item includes principal_type, principal_id, and customer_user_id. An empty string for customer_user_id indicates that the binding is cleared.
        # 
        # This parameter is required.
        self.bindings = bindings
        # The connector ID. Specify either this parameter or IntegrationId.
        self.connector_id = connector_id
        # The permission integration ID. Specify either this parameter or ConnectorId.
        self.integration_id = integration_id
        # The business identity system ID. This parameter is optional. If omitted, the default business identity system of the current database is used.
        self.user_source_id = user_source_id

    def validate(self):
        if self.bindings:
            for v1 in self.bindings:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['Bindings'] = []
        if self.bindings is not None:
            for k1 in self.bindings:
                result['Bindings'].append(k1.to_map() if k1 else None)

        if self.connector_id is not None:
            result['ConnectorId'] = self.connector_id

        if self.integration_id is not None:
            result['IntegrationId'] = self.integration_id

        if self.user_source_id is not None:
            result['UserSourceId'] = self.user_source_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.bindings = []
        if m.get('Bindings') is not None:
            for k1 in m.get('Bindings'):
                temp_model = main_models.BatchSaveDataPermissionCustomerIdentitiesRequestBindings()
                self.bindings.append(temp_model.from_map(k1))

        if m.get('ConnectorId') is not None:
            self.connector_id = m.get('ConnectorId')

        if m.get('IntegrationId') is not None:
            self.integration_id = m.get('IntegrationId')

        if m.get('UserSourceId') is not None:
            self.user_source_id = m.get('UserSourceId')

        return self



class BatchSaveDataPermissionCustomerIdentitiesRequestBindings(DaraModel):
    def __init__(
        self,
        customer_user_id: str = None,
        email: str = None,
        employee_id: str = None,
        principal_id: str = None,
        principal_type: str = None,
    ):
        # The business system user ID. The user ID in the target business system. In MaxCompute or DLF scenarios, you can pass the execution RAM role name or ARN. If this parameter is omitted or an empty string is passed, the binding is cleared.
        self.customer_user_id = customer_user_id
        # The enterprise email address. Specify exactly one of this parameter, EmployeeId, or PrincipalId. Identifies the member by the unique enterprise email address associated within the tenant.
        self.email = email
        # The enterprise employee ID. Specify exactly one of this parameter, Email, or PrincipalId. Identifies the member by the unique enterprise employee ID associated within the tenant.
        self.employee_id = employee_id
        # The principal ID. Specify exactly one of this parameter, EmployeeId, or Email. This parameter serves as the ultimate fallback identifier. It represents the stable principal_id of the member in ADA or the Alibaba Cloud RAM principal ID.
        self.principal_id = principal_id
        # The principal type. This parameter is optional. Default value: User. Valid values: User and RamRole. RamRole can only be used with PrincipalId.
        self.principal_type = principal_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.customer_user_id is not None:
            result['CustomerUserId'] = self.customer_user_id

        if self.email is not None:
            result['Email'] = self.email

        if self.employee_id is not None:
            result['EmployeeId'] = self.employee_id

        if self.principal_id is not None:
            result['PrincipalId'] = self.principal_id

        if self.principal_type is not None:
            result['PrincipalType'] = self.principal_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CustomerUserId') is not None:
            self.customer_user_id = m.get('CustomerUserId')

        if m.get('Email') is not None:
            self.email = m.get('Email')

        if m.get('EmployeeId') is not None:
            self.employee_id = m.get('EmployeeId')

        if m.get('PrincipalId') is not None:
            self.principal_id = m.get('PrincipalId')

        if m.get('PrincipalType') is not None:
            self.principal_type = m.get('PrincipalType')

        return self

