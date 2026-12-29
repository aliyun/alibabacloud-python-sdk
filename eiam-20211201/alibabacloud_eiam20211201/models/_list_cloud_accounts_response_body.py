# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam20211201 import models as main_models
from darabonba.model import DaraModel

class ListCloudAccountsResponseBody(DaraModel):
    def __init__(
        self,
        cloud_accounts: List[main_models.ListCloudAccountsResponseBodyCloudAccounts] = None,
        max_results: int = None,
        next_token: str = None,
        request_id: str = None,
        total_count: int = None,
    ):
        # The list of cloud accounts.
        self.cloud_accounts = cloud_accounts
        # The number of entries to return per page during paging in a paged query.
        self.max_results = max_results
        # The pagination token returned by the current request.
        self.next_token = next_token
        # The request ID.
        self.request_id = request_id
        # The total number of items.
        self.total_count = total_count

    def validate(self):
        if self.cloud_accounts:
            for v1 in self.cloud_accounts:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['CloudAccounts'] = []
        if self.cloud_accounts is not None:
            for k1 in self.cloud_accounts:
                result['CloudAccounts'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['MaxResults'] = self.max_results

        if self.next_token is not None:
            result['NextToken'] = self.next_token

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.total_count is not None:
            result['TotalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.cloud_accounts = []
        if m.get('CloudAccounts') is not None:
            for k1 in m.get('CloudAccounts'):
                temp_model = main_models.ListCloudAccountsResponseBodyCloudAccounts()
                self.cloud_accounts.append(temp_model.from_map(k1))

        if m.get('MaxResults') is not None:
            self.max_results = m.get('MaxResults')

        if m.get('NextToken') is not None:
            self.next_token = m.get('NextToken')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('TotalCount') is not None:
            self.total_count = m.get('TotalCount')

        return self

class ListCloudAccountsResponseBodyCloudAccounts(DaraModel):
    def __init__(
        self,
        cloud_account_external_id: str = None,
        cloud_account_health: str = None,
        cloud_account_health_check_result: main_models.ListCloudAccountsResponseBodyCloudAccountsCloudAccountHealthCheckResult = None,
        cloud_account_id: str = None,
        cloud_account_name: str = None,
        cloud_account_provider_name: str = None,
        cloud_account_site: str = None,
        cloud_account_vendor_type: str = None,
        create_time: int = None,
        description: str = None,
        instance_id: str = None,
        privilege_application_ids: List[str] = None,
        privilege_hosting_error: main_models.ListCloudAccountsResponseBodyCloudAccountsPrivilegeHostingError = None,
        privilege_hosting_state: str = None,
        privilege_status: str = None,
        update_time: int = None,
        user_sso_error: main_models.ListCloudAccountsResponseBodyCloudAccountsUserSsoError = None,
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
        # - hosting_pending: Hosting. The hosting task is submitted and being executed asynchronously. Wait for the hosting process to complete before entering the final state.
        # - hosting_completed: Hosting completed. The hosting process of the cloud account is executed successfully, and the related permission templates and hosting bindings have taken effect.
        # - hosting_failed: Hosting failed. The hosting process encounters an exception. You can view the cause of the failure and initiate hosting again.
        # - hosting_removing: Removing. The task to remove hosting is submitted and being executed asynchronously. Wait for the removal process to complete before entering the final state.
        # - hosting_remove_failed: Removal failed. The removal process encounters an exception. You can view the cause of the failure and initiate the removal again.
        self.privilege_hosting_state = privilege_hosting_state
        # The privilege switch status. Valid values:
        # - enabled: Enabled. The resource is in the active state and can be used normally.
        # - disabled: Disabled. The resource is in the stopped state and no longer takes effect. You can re-enable it to restore the resource.
        self.privilege_status = privilege_status
        # The last update time. The value is a UNIX timestamp in milliseconds.
        self.update_time = update_time
        # The user SSO operation error.
        self.user_sso_error = user_sso_error
        # The user SSO accessed state.
        self.user_sso_status = user_sso_status

    def validate(self):
        if self.cloud_account_health_check_result:
            self.cloud_account_health_check_result.validate()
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
            temp_model = main_models.ListCloudAccountsResponseBodyCloudAccountsCloudAccountHealthCheckResult()
            self.cloud_account_health_check_result = temp_model.from_map(m.get('CloudAccountHealthCheckResult'))

        if m.get('CloudAccountId') is not None:
            self.cloud_account_id = m.get('CloudAccountId')

        if m.get('CloudAccountName') is not None:
            self.cloud_account_name = m.get('CloudAccountName')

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
            temp_model = main_models.ListCloudAccountsResponseBodyCloudAccountsPrivilegeHostingError()
            self.privilege_hosting_error = temp_model.from_map(m.get('PrivilegeHostingError'))

        if m.get('PrivilegeHostingState') is not None:
            self.privilege_hosting_state = m.get('PrivilegeHostingState')

        if m.get('PrivilegeStatus') is not None:
            self.privilege_status = m.get('PrivilegeStatus')

        if m.get('UpdateTime') is not None:
            self.update_time = m.get('UpdateTime')

        if m.get('UserSsoError') is not None:
            temp_model = main_models.ListCloudAccountsResponseBodyCloudAccountsUserSsoError()
            self.user_sso_error = temp_model.from_map(m.get('UserSsoError'))

        if m.get('UserSsoStatus') is not None:
            self.user_sso_status = m.get('UserSsoStatus')

        return self

class ListCloudAccountsResponseBodyCloudAccountsUserSsoError(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
    ):
        # The error code.
        self.code = code
        # The error reason.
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

class ListCloudAccountsResponseBodyCloudAccountsPrivilegeHostingError(DaraModel):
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

class ListCloudAccountsResponseBodyCloudAccountsCloudAccountHealthCheckResult(DaraModel):
    def __init__(
        self,
        error_reason: main_models.ListCloudAccountsResponseBodyCloudAccountsCloudAccountHealthCheckResultErrorReason = None,
        last_check_time: int = None,
        result: str = None,
    ):
        # The error reason. This field returns a value when the health check status is unhealthy.
        self.error_reason = error_reason
        # The last check time. The value is a UNIX timestamp in milliseconds.
        self.last_check_time = last_check_time
        # The health check result of the cloud account. Valid values:
        # - success: Success
        # - failed: Failure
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
            temp_model = main_models.ListCloudAccountsResponseBodyCloudAccountsCloudAccountHealthCheckResultErrorReason()
            self.error_reason = temp_model.from_map(m.get('ErrorReason'))

        if m.get('LastCheckTime') is not None:
            self.last_check_time = m.get('LastCheckTime')

        if m.get('Result') is not None:
            self.result = m.get('Result')

        return self

class ListCloudAccountsResponseBodyCloudAccountsCloudAccountHealthCheckResultErrorReason(DaraModel):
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

