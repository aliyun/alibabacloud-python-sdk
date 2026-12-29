# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam20211201 import models as main_models
from darabonba.model import DaraModel

class GetCloudAccountResponseBody(DaraModel):
    def __init__(
        self,
        cloud_account: main_models.GetCloudAccountResponseBodyCloudAccount = None,
        request_id: str = None,
    ):
        # The cloud account details.
        self.cloud_account = cloud_account
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.cloud_account:
            self.cloud_account.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_account is not None:
            result['CloudAccount'] = self.cloud_account.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccount') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccount()
            self.cloud_account = temp_model.from_map(m.get('CloudAccount'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetCloudAccountResponseBodyCloudAccount(DaraModel):
    def __init__(
        self,
        cloud_account_external_id: str = None,
        cloud_account_health: str = None,
        cloud_account_health_check_result: main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountHealthCheckResult = None,
        cloud_account_id: str = None,
        cloud_account_name: str = None,
        cloud_account_owner: main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountOwner = None,
        cloud_account_provider_config: main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountProviderConfig = None,
        cloud_account_provider_name: str = None,
        cloud_account_site: str = None,
        cloud_account_vendor_type: str = None,
        create_time: int = None,
        description: str = None,
        instance_id: str = None,
        privilege_application_ids: List[str] = None,
        privilege_hosting_error: main_models.GetCloudAccountResponseBodyCloudAccountPrivilegeHostingError = None,
        privilege_hosting_state: str = None,
        privilege_status: str = None,
        update_time: int = None,
        user_sso_error: main_models.GetCloudAccountResponseBodyCloudAccountUserSsoError = None,
        user_sso_status: str = None,
    ):
        # The external unique identifier of the cloud account.
        self.cloud_account_external_id = cloud_account_external_id
        # The health status of the cloud account. Valid values:
        # - healthy: Healthy
        # - unhealthy: Unhealthy
        # - unknown: Unknown
        self.cloud_account_health = cloud_account_health
        # The health check result of the cloud account.
        self.cloud_account_health_check_result = cloud_account_health_check_result
        # The cloud account ID.
        self.cloud_account_id = cloud_account_id
        # The cloud account name.
        self.cloud_account_name = cloud_account_name
        # The approval owner of the cloud account.
        self.cloud_account_owner = cloud_account_owner
        # The identity provider configuration information.
        self.cloud_account_provider_config = cloud_account_provider_config
        # The identity provider name.
        self.cloud_account_provider_name = cloud_account_provider_name
        # The cloud account site. Valid values:
        # - china_mainland: The Chinese mainland
        # - global: Global
        self.cloud_account_site = cloud_account_site
        # The cloud account type. Valid values:
        # 
        # - alibaba_cloud: Alibaba Cloud
        self.cloud_account_vendor_type = cloud_account_vendor_type
        # The creation time. The value is a UNIX timestamp in milliseconds.
        self.create_time = create_time
        # The cloud account description.
        self.description = description
        # The instance ID.
        self.instance_id = instance_id
        # The list of associated privilege application IDs.
        self.privilege_application_ids = privilege_application_ids
        # The cause of the privilege hosting or removal failure.
        self.privilege_hosting_error = privilege_hosting_error
        # The hosting state of the cloud account. Default value: hosting_unmanaged. Valid values:
        # - hosting_unmanaged: Unmanaged. The cloud account has not initiated hosting and is in the initial state.
        # - hosting_pending: Hosting. The hosting task is submitted and being executed asynchronously. Wait for the hosting process to complete to enter the final state.
        # - hosting_completed: Hosting completed. The hosting process of the cloud account is executed successfully, and the related permission templates and hosting bindings have taken effect.
        # - hosting_failed: Hosting failed. The hosting process encounters an exception. You can view the cause of the failure and initiate hosting again.
        # - hosting_removing: Removing. The task to remove hosting is submitted and being executed asynchronously. Wait for the removal process to complete to enter the final state.
        # - hosting_remove_failed: Removal failed. The process to remove hosting encounters an exception. You can view the cause of the failure and initiate removal again.
        self.privilege_hosting_state = privilege_hosting_state
        # The privilege switch status. Valid values:
        # - enabled: Enabled. The resource is in an active state and can be used normally.
        # - disabled: Disabled. The resource is in a stopped state and no longer takes effect. You can re-enable it to restore the resource.
        self.privilege_status = privilege_status
        # The last update time. The value is a UNIX timestamp in milliseconds.
        self.update_time = update_time
        # The user SSO operation error.
        self.user_sso_error = user_sso_error
        # The user SSO accessed state. Valid values: init (Not prepared), preparing (Preparing), prepared (Prepared), prepare_failed (Preparation failed), enabling (Enabling), enabled (Enabled), enable_failed (Enabling failed), disabled (Disabled), rolling_back (In backoff), and rollback_failed (Backoff failed). Call GetCloudAccount to query the asynchronous result.
        self.user_sso_status = user_sso_status

    def validate(self):
        if self.cloud_account_health_check_result:
            self.cloud_account_health_check_result.validate()
        if self.cloud_account_owner:
            self.cloud_account_owner.validate()
        if self.cloud_account_provider_config:
            self.cloud_account_provider_config.validate()
        if self.privilege_hosting_error:
            self.privilege_hosting_error.validate()
        if self.user_sso_error:
            self.user_sso_error.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_account_external_id is not None:
            result['CloudAccountExternalId'] = self.cloud_account_external_id

        if self.cloud_account_health is not None:
            result['CloudAccountHealth'] = self.cloud_account_health

        if self.cloud_account_health_check_result is not None:
            result['CloudAccountHealthCheckResult'] = self.cloud_account_health_check_result.to_map()

        if self.cloud_account_id is not None:
            result['CloudAccountId'] = self.cloud_account_id

        if self.cloud_account_name is not None:
            result['CloudAccountName'] = self.cloud_account_name

        if self.cloud_account_owner is not None:
            result['CloudAccountOwner'] = self.cloud_account_owner.to_map()

        if self.cloud_account_provider_config is not None:
            result['CloudAccountProviderConfig'] = self.cloud_account_provider_config.to_map()

        if self.cloud_account_provider_name is not None:
            result['CloudAccountProviderName'] = self.cloud_account_provider_name

        if self.cloud_account_site is not None:
            result['CloudAccountSite'] = self.cloud_account_site

        if self.cloud_account_vendor_type is not None:
            result['CloudAccountVendorType'] = self.cloud_account_vendor_type

        if self.create_time is not None:
            result['CreateTime'] = self.create_time

        if self.description is not None:
            result['Description'] = self.description

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.privilege_application_ids is not None:
            result['PrivilegeApplicationIds'] = self.privilege_application_ids

        if self.privilege_hosting_error is not None:
            result['PrivilegeHostingError'] = self.privilege_hosting_error.to_map()

        if self.privilege_hosting_state is not None:
            result['PrivilegeHostingState'] = self.privilege_hosting_state

        if self.privilege_status is not None:
            result['PrivilegeStatus'] = self.privilege_status

        if self.update_time is not None:
            result['UpdateTime'] = self.update_time

        if self.user_sso_error is not None:
            result['UserSsoError'] = self.user_sso_error.to_map()

        if self.user_sso_status is not None:
            result['UserSsoStatus'] = self.user_sso_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CloudAccountExternalId') is not None:
            self.cloud_account_external_id = m.get('CloudAccountExternalId')

        if m.get('CloudAccountHealth') is not None:
            self.cloud_account_health = m.get('CloudAccountHealth')

        if m.get('CloudAccountHealthCheckResult') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountHealthCheckResult()
            self.cloud_account_health_check_result = temp_model.from_map(m.get('CloudAccountHealthCheckResult'))

        if m.get('CloudAccountId') is not None:
            self.cloud_account_id = m.get('CloudAccountId')

        if m.get('CloudAccountName') is not None:
            self.cloud_account_name = m.get('CloudAccountName')

        if m.get('CloudAccountOwner') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountOwner()
            self.cloud_account_owner = temp_model.from_map(m.get('CloudAccountOwner'))

        if m.get('CloudAccountProviderConfig') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountProviderConfig()
            self.cloud_account_provider_config = temp_model.from_map(m.get('CloudAccountProviderConfig'))

        if m.get('CloudAccountProviderName') is not None:
            self.cloud_account_provider_name = m.get('CloudAccountProviderName')

        if m.get('CloudAccountSite') is not None:
            self.cloud_account_site = m.get('CloudAccountSite')

        if m.get('CloudAccountVendorType') is not None:
            self.cloud_account_vendor_type = m.get('CloudAccountVendorType')

        if m.get('CreateTime') is not None:
            self.create_time = m.get('CreateTime')

        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PrivilegeApplicationIds') is not None:
            self.privilege_application_ids = m.get('PrivilegeApplicationIds')

        if m.get('PrivilegeHostingError') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccountPrivilegeHostingError()
            self.privilege_hosting_error = temp_model.from_map(m.get('PrivilegeHostingError'))

        if m.get('PrivilegeHostingState') is not None:
            self.privilege_hosting_state = m.get('PrivilegeHostingState')

        if m.get('PrivilegeStatus') is not None:
            self.privilege_status = m.get('PrivilegeStatus')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('UserSsoError') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccountUserSsoError()
            self.user_sso_error = temp_model.from_map(m.get('UserSsoError'))

        if m.get('UserSsoStatus') is not None:
            self.user_sso_status = m.get('UserSsoStatus')

        return self

class GetCloudAccountResponseBodyCloudAccountUserSsoError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The error code.
        self.code = code
        # The error cause.
        self.message = message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        return self

class GetCloudAccountResponseBodyCloudAccountPrivilegeHostingError(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
    ):
        # The error code of the failure.
        self.error_code = error_code
        # The failure message.
        self.error_message = error_message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        return self

class GetCloudAccountResponseBodyCloudAccountCloudAccountProviderConfig(DaraModel):
    def __init__(
        self,
        audience: str = None,
        authorization_server_id: str = None,
        issuer: str = None,
        oidc_jwks_endpoint: str = None,
    ):
        # The audience identifier.
        self.audience = audience
        # The authorization server ID.
        self.authorization_server_id = authorization_server_id
        # The issuer.
        self.issuer = issuer
        # The signature verification public key endpoint.
        self.oidc_jwks_endpoint = oidc_jwks_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.audience is not None:
            result['Audience'] = self.audience

        if self.authorization_server_id is not None:
            result['AuthorizationServerId'] = self.authorization_server_id

        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.oidc_jwks_endpoint is not None:
            result['OidcJwksEndpoint'] = self.oidc_jwks_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Audience') is not None:
            self.audience = m.get('Audience')

        if m.get('AuthorizationServerId') is not None:
            self.authorization_server_id = m.get('AuthorizationServerId')

        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('OidcJwksEndpoint') is not None:
            self.oidc_jwks_endpoint = m.get('OidcJwksEndpoint')

        return self

class GetCloudAccountResponseBodyCloudAccountCloudAccountOwner(DaraModel):
    def __init__(
        self,
        user_ids: List[str] = None,
    ):
        # The user IDs of the owners. If not configured, an empty array is returned.
        self.user_ids = user_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.user_ids is not None:
            result['UserIds'] = self.user_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('UserIds') is not None:
            self.user_ids = m.get('UserIds')

        return self

class GetCloudAccountResponseBodyCloudAccountCloudAccountHealthCheckResult(DaraModel):
    def __init__(
        self,
        error_reason: main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountHealthCheckResultErrorReason = None,
        last_check_time: int = None,
        result: str = None,
    ):
        # The error reason. This field returns a value when the health check status is unhealthy.
        self.error_reason = error_reason
        # The last check time. The value is a UNIX timestamp in milliseconds.
        self.last_check_time = last_check_time
        # The health check result of the cloud account. Valid values:
        # 
        # - success: Success
        # - failed: Failed
        self.result = result

    def validate(self):
        if self.error_reason:
            self.error_reason.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_reason is not None:
            result['ErrorReason'] = self.error_reason.to_map()

        if self.last_check_time is not None:
            result['LastCheckTime'] = self.last_check_time

        if self.result is not None:
            result['Result'] = self.result

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorReason') is not None:
            temp_model = main_models.GetCloudAccountResponseBodyCloudAccountCloudAccountHealthCheckResultErrorReason()
            self.error_reason = temp_model.from_map(m.get('ErrorReason'))

        if m.get('LastCheckTime') is not None:
            self.last_check_time = m.get('LastCheckTime')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        return self

class GetCloudAccountResponseBodyCloudAccountCloudAccountHealthCheckResultErrorReason(DaraModel):
    def __init__(
        self,
        error_code: str = None,
        error_message: str = None,
    ):
        # The error code.
        self.error_code = error_code
        # The error message.
        self.error_message = error_message

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_message is not None:
            result['ErrorMessage'] = self.error_message

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorMessage') is not None:
            self.error_message = m.get('ErrorMessage')

        return self

