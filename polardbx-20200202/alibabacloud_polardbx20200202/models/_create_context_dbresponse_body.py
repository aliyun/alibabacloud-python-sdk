# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_polardbx20200202 import models as main_models
from darabonba.model import DaraModel

class CreateContextDBResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: main_models.CreateContextDBResponseBodyAccessDeniedDetail = None,
        data: main_models.CreateContextDBResponseBodyData = None,
        request_id: str = None,
    ):
        # The details of the access denial.
        self.access_denied_detail = access_denied_detail
        # The returned result.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.access_denied_detail:
            self.access_denied_detail.validate()
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail.to_map()

        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            temp_model = main_models.CreateContextDBResponseBodyAccessDeniedDetail()
            self.access_denied_detail = temp_model.from_map(m.get('AccessDeniedDetail'))

        if m.get('Data') is not None:
            temp_model = main_models.CreateContextDBResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class CreateContextDBResponseBodyData(DaraModel):
    def __init__(
        self,
        context_dbadmin_key: str = None,
        context_dbinstance_name: str = None,
        dbinstance_name: str = None,
        dashboard_replica_set_name: str = None,
        open_search_instance_name: str = None,
        service_replica_set_name: str = None,
        task_id: int = None,
    ):
        # The administrator key for the context service.
        self.context_dbadmin_key = context_dbadmin_key
        # The name of the context service instance.
        self.context_dbinstance_name = context_dbinstance_name
        # The instance ID.
        self.dbinstance_name = dbinstance_name
        # The name of the dashboard replica set for the context service.
        self.dashboard_replica_set_name = dashboard_replica_set_name
        # The name of the PolarDB-X Search instance.
        self.open_search_instance_name = open_search_instance_name
        # The name of the service replica set for the context service.
        self.service_replica_set_name = service_replica_set_name
        # The task ID.
        self.task_id = task_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.context_dbadmin_key is not None:
            result['ContextDBAdminKey'] = self.context_dbadmin_key

        if self.context_dbinstance_name is not None:
            result['ContextDBInstanceName'] = self.context_dbinstance_name

        if self.dbinstance_name is not None:
            result['DBInstanceName'] = self.dbinstance_name

        if self.dashboard_replica_set_name is not None:
            result['DashboardReplicaSetName'] = self.dashboard_replica_set_name

        if self.open_search_instance_name is not None:
            result['OpenSearchInstanceName'] = self.open_search_instance_name

        if self.service_replica_set_name is not None:
            result['ServiceReplicaSetName'] = self.service_replica_set_name

        if self.task_id is not None:
            result['TaskId'] = self.task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ContextDBAdminKey') is not None:
            self.context_dbadmin_key = m.get('ContextDBAdminKey')

        if m.get('ContextDBInstanceName') is not None:
            self.context_dbinstance_name = m.get('ContextDBInstanceName')

        if m.get('DBInstanceName') is not None:
            self.dbinstance_name = m.get('DBInstanceName')

        if m.get('DashboardReplicaSetName') is not None:
            self.dashboard_replica_set_name = m.get('DashboardReplicaSetName')

        if m.get('OpenSearchInstanceName') is not None:
            self.open_search_instance_name = m.get('OpenSearchInstanceName')

        if m.get('ServiceReplicaSetName') is not None:
            self.service_replica_set_name = m.get('ServiceReplicaSetName')

        if m.get('TaskId') is not None:
            self.task_id = m.get('TaskId')

        return self

class CreateContextDBResponseBodyAccessDeniedDetail(DaraModel):
    def __init__(
        self,
        auth_action: str = None,
        auth_principal_display_name: str = None,
        auth_principal_owner_id: str = None,
        auth_principal_type: str = None,
        encoded_diagnostic_message: str = None,
        no_permission_type: str = None,
        policy_type: str = None,
    ):
        # The description is as stated above.
        self.auth_action = auth_action
        # The display name of the authentication principal.
        self.auth_principal_display_name = auth_principal_display_name
        # The owner ID of the authentication principal.
        self.auth_principal_owner_id = auth_principal_owner_id
        # The type of the authentication principal.
        self.auth_principal_type = auth_principal_type
        # The encoded diagnostic message.
        self.encoded_diagnostic_message = encoded_diagnostic_message
        # NoPermissionType
        self.no_permission_type = no_permission_type
        # The policy type.
        self.policy_type = policy_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_action is not None:
            result['AuthAction'] = self.auth_action

        if self.auth_principal_display_name is not None:
            result['AuthPrincipalDisplayName'] = self.auth_principal_display_name

        if self.auth_principal_owner_id is not None:
            result['AuthPrincipalOwnerId'] = self.auth_principal_owner_id

        if self.auth_principal_type is not None:
            result['AuthPrincipalType'] = self.auth_principal_type

        if self.encoded_diagnostic_message is not None:
            result['EncodedDiagnosticMessage'] = self.encoded_diagnostic_message

        if self.no_permission_type is not None:
            result['NoPermissionType'] = self.no_permission_type

        if self.policy_type is not None:
            result['PolicyType'] = self.policy_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthAction') is not None:
            self.auth_action = m.get('AuthAction')

        if m.get('AuthPrincipalDisplayName') is not None:
            self.auth_principal_display_name = m.get('AuthPrincipalDisplayName')

        if m.get('AuthPrincipalOwnerId') is not None:
            self.auth_principal_owner_id = m.get('AuthPrincipalOwnerId')

        if m.get('AuthPrincipalType') is not None:
            self.auth_principal_type = m.get('AuthPrincipalType')

        if m.get('EncodedDiagnosticMessage') is not None:
            self.encoded_diagnostic_message = m.get('EncodedDiagnosticMessage')

        if m.get('NoPermissionType') is not None:
            self.no_permission_type = m.get('NoPermissionType')

        if m.get('PolicyType') is not None:
            self.policy_type = m.get('PolicyType')

        return self

