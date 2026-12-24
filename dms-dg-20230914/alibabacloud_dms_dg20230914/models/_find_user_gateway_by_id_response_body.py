# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_dms_dg20230914 import models as main_models
from darabonba.model import DaraModel

class FindUserGatewayByIdResponseBody(DaraModel):
    def __init__(
        self,
        access_denied_detail: main_models.FindUserGatewayByIdResponseBodyAccessDeniedDetail = None,
        code: str = None,
        error_msg: str = None,
        gateway: main_models.FindUserGatewayByIdResponseBodyGateway = None,
        request_id: str = None,
        success: bool = None,
    ):
        # The details of the access denial.
        self.access_denied_detail = access_denied_detail
        # The response code.
        self.code = code
        # The error message.
        self.error_msg = error_msg
        # The gateway details.
        self.gateway = gateway
        # The request ID, which is used to locate logs and troubleshoot issues.
        self.request_id = request_id
        # Specifies whether the request is successful. Valid values:
        # 
        # - **true**: The request is successful.                                 
        # - **false**: The request fails.
        self.success = success

    def validate(self):
        if self.access_denied_detail:
            self.access_denied_detail.validate()
        if self.gateway:
            self.gateway.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_denied_detail is not None:
            result['AccessDeniedDetail'] = self.access_denied_detail.to_map()

        if self.code is not None:
            result['Code'] = self.code

        if self.error_msg is not None:
            result['ErrorMsg'] = self.error_msg

        if self.gateway is not None:
            result['Gateway'] = self.gateway.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessDeniedDetail') is not None:
            temp_model = main_models.FindUserGatewayByIdResponseBodyAccessDeniedDetail()
            self.access_denied_detail = temp_model.from_map(m.get('AccessDeniedDetail'))

        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('ErrorMsg') is not None:
            self.error_msg = m.get('ErrorMsg')

        if m.get('Gateway') is not None:
            temp_model = main_models.FindUserGatewayByIdResponseBodyGateway()
            self.gateway = temp_model.from_map(m.get('Gateway'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class FindUserGatewayByIdResponseBodyGateway(DaraModel):
    def __init__(
        self,
        creator_id: str = None,
        dg_version: str = None,
        exception_msg: str = None,
        gateway_desc: str = None,
        gateway_id: str = None,
        gateway_name: str = None,
        num_of_exception_instance: int = None,
        num_of_running_instance: int = None,
        region_id: str = None,
        status: str = None,
        user_id: str = None,
    ):
        # The creator of the gateway.
        self.creator_id = creator_id
        # The DG version.
        self.dg_version = dg_version
        # The error message.
        self.exception_msg = exception_msg
        # The gateway description.
        self.gateway_desc = gateway_desc
        # The gateway ID.
        self.gateway_id = gateway_id
        # The gateway name.
        # 
        # This parameter is required.
        self.gateway_name = gateway_name
        # The number of abnormal gateway nodes.
        self.num_of_exception_instance = num_of_exception_instance
        # The number of running gateway nodes.
        self.num_of_running_instance = num_of_running_instance
        # The region ID.
        self.region_id = region_id
        # The status.
        self.status = status
        # The user ID.
        self.user_id = user_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.creator_id is not None:
            result['CreatorId'] = self.creator_id

        if self.dg_version is not None:
            result['DgVersion'] = self.dg_version

        if self.exception_msg is not None:
            result['ExceptionMsg'] = self.exception_msg

        if self.gateway_desc is not None:
            result['GatewayDesc'] = self.gateway_desc

        if self.gateway_id is not None:
            result['GatewayId'] = self.gateway_id

        if self.gateway_name is not None:
            result['GatewayName'] = self.gateway_name

        if self.num_of_exception_instance is not None:
            result['NumOfExceptionInstance'] = self.num_of_exception_instance

        if self.num_of_running_instance is not None:
            result['NumOfRunningInstance'] = self.num_of_running_instance

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.status is not None:
            result['Status'] = self.status

        if self.user_id is not None:
            result['UserId'] = self.user_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatorId') is not None:
            self.creator_id = m.get('CreatorId')

        if m.get('DgVersion') is not None:
            self.dg_version = m.get('DgVersion')

        if m.get('ExceptionMsg') is not None:
            self.exception_msg = m.get('ExceptionMsg')

        if m.get('GatewayDesc') is not None:
            self.gateway_desc = m.get('GatewayDesc')

        if m.get('GatewayId') is not None:
            self.gateway_id = m.get('GatewayId')

        if m.get('GatewayName') is not None:
            self.gateway_name = m.get('GatewayName')

        if m.get('NumOfExceptionInstance') is not None:
            self.num_of_exception_instance = m.get('NumOfExceptionInstance')

        if m.get('NumOfRunningInstance') is not None:
            self.num_of_running_instance = m.get('NumOfRunningInstance')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UserId') is not None:
            self.user_id = m.get('UserId')

        return self

class FindUserGatewayByIdResponseBodyAccessDeniedDetail(DaraModel):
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
        # The name of the API operation.
        self.auth_action = auth_action
        # The identity used for authentication in the request.
        self.auth_principal_display_name = auth_principal_display_name
        # The owner ID of the authentication principal.
        self.auth_principal_owner_id = auth_principal_owner_id
        # The type of the authentication principal.
        self.auth_principal_type = auth_principal_type
        # The encoded complete diagnostic message.
        self.encoded_diagnostic_message = encoded_diagnostic_message
        # The cause of the authentication failure.
        self.no_permission_type = no_permission_type
        # The type of the policy that caused the authentication failure.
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

