# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_accessanalyzer20240201 import models as main_models
from darabonba.model import DaraModel

class GetFindingResponseBody(DaraModel):
    def __init__(
        self,
        finding: main_models.GetFindingResponseBodyFinding = None,
        request_id: str = None,
    ):
        # The finding information.
        self.finding = finding
        # The ID of the request.
        self.request_id = request_id

    def validate(self):
        if self.finding:
            self.finding.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.finding is not None:
            result['Finding'] = self.finding.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Finding') is not None:
            temp_model = main_models.GetFindingResponseBodyFinding()
            self.finding = temp_model.from_map(m.get('Finding'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class GetFindingResponseBodyFinding(DaraModel):
    def __init__(
        self,
        analyzed_time: str = None,
        created_time: str = None,
        error: str = None,
        finding_detail: main_models.GetFindingResponseBodyFindingFindingDetail = None,
        finding_type: str = None,
        id: str = None,
        resource_arn: str = None,
        resource_owner_account: str = None,
        resource_type: str = None,
        status: str = None,
        updated_time: str = None,
    ):
        # The time when the resource was last analyzed. The time is in ISO 8601 format and the UTC time zone.
        self.analyzed_time = analyzed_time
        # The time when the finding for the resource was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The error message during the analysis process. The value is null if no error occurs.
        self.error = error
        # The finding details.
        self.finding_detail = finding_detail
        # The type of the finding.
        self.finding_type = finding_type
        # Finding Id
        self.id = id
        # The ARN of the resource.
        self.resource_arn = resource_arn
        # The ID of the account that owns the resource analyzed by the finding.
        self.resource_owner_account = resource_owner_account
        # The type of the resource, formatted as the unified identifier definition for Alibaba Cloud resources.
        self.resource_type = resource_type
        # The status of the finding.
        self.status = status
        # The time when the finding for the resource was updated. The time is in ISO 8601 format and the UTC time zone.
        self.updated_time = updated_time

    def validate(self):
        if self.finding_detail:
            self.finding_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.analyzed_time is not None:
            result['AnalyzedTime'] = self.analyzed_time

        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.error is not None:
            result['Error'] = self.error

        if self.finding_detail is not None:
            result['FindingDetail'] = self.finding_detail.to_map()

        if self.finding_type is not None:
            result['FindingType'] = self.finding_type

        if self.id is not None:
            result['Id'] = self.id

        if self.resource_arn is not None:
            result['ResourceArn'] = self.resource_arn

        if self.resource_owner_account is not None:
            result['ResourceOwnerAccount'] = self.resource_owner_account

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        if self.status is not None:
            result['Status'] = self.status

        if self.updated_time is not None:
            result['UpdatedTime'] = self.updated_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AnalyzedTime') is not None:
            self.analyzed_time = m.get('AnalyzedTime')

        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Error') is not None:
            self.error = m.get('Error')

        if m.get('FindingDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetail()
            self.finding_detail = temp_model.from_map(m.get('FindingDetail'))

        if m.get('FindingType') is not None:
            self.finding_type = m.get('FindingType')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('ResourceArn') is not None:
            self.resource_arn = m.get('ResourceArn')

        if m.get('ResourceOwnerAccount') is not None:
            self.resource_owner_account = m.get('ResourceOwnerAccount')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        if m.get('UpdatedTime') is not None:
            self.updated_time = m.get('UpdatedTime')

        return self

class GetFindingResponseBodyFindingFindingDetail(DaraModel):
    def __init__(
        self,
        external_access_detail: main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetail = None,
        inactive_role_detail: main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetail = None,
        inactive_user_detail: main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetail = None,
        over_privileged_role_detail: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetail = None,
        over_privileged_user_detail: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetail = None,
        privilege_escalation_role_detail: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetail = None,
        privilege_escalation_user_detail: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetail = None,
        super_role_detail: main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetail = None,
        super_user_detail: main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetail = None,
    ):
        # The details of the external access analysis type.
        self.external_access_detail = external_access_detail
        # The details of the inactive role type.
        self.inactive_role_detail = inactive_role_detail
        # The details of the inactive user type.
        self.inactive_user_detail = inactive_user_detail
        # The details of the over-privileged role type.
        self.over_privileged_role_detail = over_privileged_role_detail
        # The details of the over-authorization user type.
        self.over_privileged_user_detail = over_privileged_user_detail
        # The details of the privilege escalation role type.
        self.privilege_escalation_role_detail = privilege_escalation_role_detail
        # The details of the privilege escalation user type.
        self.privilege_escalation_user_detail = privilege_escalation_user_detail
        # The details of the super administrator role type.
        self.super_role_detail = super_role_detail
        # The details of the super administrator user type.
        self.super_user_detail = super_user_detail

    def validate(self):
        if self.external_access_detail:
            self.external_access_detail.validate()
        if self.inactive_role_detail:
            self.inactive_role_detail.validate()
        if self.inactive_user_detail:
            self.inactive_user_detail.validate()
        if self.over_privileged_role_detail:
            self.over_privileged_role_detail.validate()
        if self.over_privileged_user_detail:
            self.over_privileged_user_detail.validate()
        if self.privilege_escalation_role_detail:
            self.privilege_escalation_role_detail.validate()
        if self.privilege_escalation_user_detail:
            self.privilege_escalation_user_detail.validate()
        if self.super_role_detail:
            self.super_role_detail.validate()
        if self.super_user_detail:
            self.super_user_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.external_access_detail is not None:
            result['ExternalAccessDetail'] = self.external_access_detail.to_map()

        if self.inactive_role_detail is not None:
            result['InactiveRoleDetail'] = self.inactive_role_detail.to_map()

        if self.inactive_user_detail is not None:
            result['InactiveUserDetail'] = self.inactive_user_detail.to_map()

        if self.over_privileged_role_detail is not None:
            result['OverPrivilegedRoleDetail'] = self.over_privileged_role_detail.to_map()

        if self.over_privileged_user_detail is not None:
            result['OverPrivilegedUserDetail'] = self.over_privileged_user_detail.to_map()

        if self.privilege_escalation_role_detail is not None:
            result['PrivilegeEscalationRoleDetail'] = self.privilege_escalation_role_detail.to_map()

        if self.privilege_escalation_user_detail is not None:
            result['PrivilegeEscalationUserDetail'] = self.privilege_escalation_user_detail.to_map()

        if self.super_role_detail is not None:
            result['SuperRoleDetail'] = self.super_role_detail.to_map()

        if self.super_user_detail is not None:
            result['SuperUserDetail'] = self.super_user_detail.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ExternalAccessDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetail()
            self.external_access_detail = temp_model.from_map(m.get('ExternalAccessDetail'))

        if m.get('InactiveRoleDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetail()
            self.inactive_role_detail = temp_model.from_map(m.get('InactiveRoleDetail'))

        if m.get('InactiveUserDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetail()
            self.inactive_user_detail = temp_model.from_map(m.get('InactiveUserDetail'))

        if m.get('OverPrivilegedRoleDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetail()
            self.over_privileged_role_detail = temp_model.from_map(m.get('OverPrivilegedRoleDetail'))

        if m.get('OverPrivilegedUserDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetail()
            self.over_privileged_user_detail = temp_model.from_map(m.get('OverPrivilegedUserDetail'))

        if m.get('PrivilegeEscalationRoleDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetail()
            self.privilege_escalation_role_detail = temp_model.from_map(m.get('PrivilegeEscalationRoleDetail'))

        if m.get('PrivilegeEscalationUserDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetail()
            self.privilege_escalation_user_detail = temp_model.from_map(m.get('PrivilegeEscalationUserDetail'))

        if m.get('SuperRoleDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetail()
            self.super_role_detail = temp_model.from_map(m.get('SuperRoleDetail'))

        if m.get('SuperUserDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetail()
            self.super_user_detail = temp_model.from_map(m.get('SuperUserDetail'))

        return self

class GetFindingResponseBodyFindingFindingDetailSuperUserDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The operations that the RAM identity can access under this service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperUserDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperUserDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperRoleDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The operations that the RAM identity can access under this service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperRoleDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailSuperRoleDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The operations that the RAM identity can access under this service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationUserDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The operations that the RAM identity can access under this service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailPrivilegeEscalationRoleDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The operations that the RAM identity can access under this service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedUserDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The number of actions accessible to the RAM identity under the service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailOverPrivilegedRoleDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveUserDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The number of actions accessible to the RAM identity under the service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveUserDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveUserDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveRoleDetail(DaraModel):
    def __init__(
        self,
        identity_detail: main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailIdentityDetail = None,
        service_details: List[main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetails] = None,
        service_summary: main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceSummary = None,
    ):
        # The identity details.
        self.identity_detail = identity_detail
        # The list of details about the services accessible to the RAM identity.
        self.service_details = service_details
        # The number of services accessible to and accessed by the RAM identity.
        self.service_summary = service_summary

    def validate(self):
        if self.identity_detail:
            self.identity_detail.validate()
        if self.service_details:
            for v1 in self.service_details:
                 if v1:
                    v1.validate()
        if self.service_summary:
            self.service_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_detail is not None:
            result['IdentityDetail'] = self.identity_detail.to_map()

        result['ServiceDetails'] = []
        if self.service_details is not None:
            for k1 in self.service_details:
                result['ServiceDetails'].append(k1.to_map() if k1 else None)

        if self.service_summary is not None:
            result['ServiceSummary'] = self.service_summary.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('IdentityDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailIdentityDetail()
            self.identity_detail = temp_model.from_map(m.get('IdentityDetail'))

        self.service_details = []
        if m.get('ServiceDetails') is not None:
            for k1 in m.get('ServiceDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetails()
                self.service_details.append(temp_model.from_map(k1))

        if m.get('ServiceSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceSummary()
            self.service_summary = temp_model.from_map(m.get('ServiceSummary'))

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of cloud services accessed by the RAM identity within the calculation period.
        self.accessed = accessed
        # The number of cloud services accessible to the RAM identity.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetails(DaraModel):
    def __init__(
        self,
        action_details: List[main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetailsActionDetails] = None,
        action_summary: main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetailsActionSummary = None,
        last_accessed_time: str = None,
        ramcode: str = None,
        service_codes: List[str] = None,
    ):
        # The list of details about the actions accessible to the RAM identity under the service.
        self.action_details = action_details
        # The number of actions accessible to and accessed by the RAM identity under the service.
        self.action_summary = action_summary
        # The date and time when the RAM identity last attempted to access the service. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time
        # The RAM code of the cloud service.
        self.ramcode = ramcode
        # The list of associated cloud service codes.
        self.service_codes = service_codes

    def validate(self):
        if self.action_details:
            for v1 in self.action_details:
                 if v1:
                    v1.validate()
        if self.action_summary:
            self.action_summary.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ActionDetails'] = []
        if self.action_details is not None:
            for k1 in self.action_details:
                result['ActionDetails'].append(k1.to_map() if k1 else None)

        if self.action_summary is not None:
            result['ActionSummary'] = self.action_summary.to_map()

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        if self.ramcode is not None:
            result['RAMCode'] = self.ramcode

        if self.service_codes is not None:
            result['ServiceCodes'] = self.service_codes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.action_details = []
        if m.get('ActionDetails') is not None:
            for k1 in m.get('ActionDetails'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetailsActionDetails()
                self.action_details.append(temp_model.from_map(k1))

        if m.get('ActionSummary') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetailsActionSummary()
            self.action_summary = temp_model.from_map(m.get('ActionSummary'))

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        if m.get('RAMCode') is not None:
            self.ramcode = m.get('RAMCode')

        if m.get('ServiceCodes') is not None:
            self.service_codes = m.get('ServiceCodes')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetailsActionSummary(DaraModel):
    def __init__(
        self,
        accessed: int = None,
        granted: int = None,
    ):
        # The number of actions accessed by the RAM identity under the service within the calculation period.
        self.accessed = accessed
        # The number of actions accessible to the RAM identity under the service.
        self.granted = granted

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.accessed is not None:
            result['Accessed'] = self.accessed

        if self.granted is not None:
            result['Granted'] = self.granted

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Accessed') is not None:
            self.accessed = m.get('Accessed')

        if m.get('Granted') is not None:
            self.granted = m.get('Granted')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailServiceDetailsActionDetails(DaraModel):
    def __init__(
        self,
        action_name: str = None,
        is_privilege: bool = None,
        last_accessed_time: str = None,
    ):
        # The action information of the cloud service.
        self.action_name = action_name
        # Indicates whether the action is a privileged action.
        self.is_privilege = is_privilege
        # The date and time when the RAM identity last attempted to access the action. The time is in ISO 8601 format and the UTC time zone.
        self.last_accessed_time = last_accessed_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action_name is not None:
            result['ActionName'] = self.action_name

        if self.is_privilege is not None:
            result['IsPrivilege'] = self.is_privilege

        if self.last_accessed_time is not None:
            result['LastAccessedTime'] = self.last_accessed_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActionName') is not None:
            self.action_name = m.get('ActionName')

        if m.get('IsPrivilege') is not None:
            self.is_privilege = m.get('IsPrivilege')

        if m.get('LastAccessedTime') is not None:
            self.last_accessed_time = m.get('LastAccessedTime')

        return self

class GetFindingResponseBodyFindingFindingDetailInactiveRoleDetailIdentityDetail(DaraModel):
    def __init__(
        self,
        created_time: str = None,
        id: str = None,
        last_active_time: str = None,
    ):
        # The time when the identity (RAM user or role) was created. The time is in ISO 8601 format and the UTC time zone.
        self.created_time = created_time
        # The unique ID of the identity.
        self.id = id
        # The time when the identity was last active. The time is in ISO 8601 format and the UTC time zone.
        self.last_active_time = last_active_time

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.created_time is not None:
            result['CreatedTime'] = self.created_time

        if self.id is not None:
            result['Id'] = self.id

        if self.last_active_time is not None:
            result['LastActiveTime'] = self.last_active_time

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CreatedTime') is not None:
            self.created_time = m.get('CreatedTime')

        if m.get('Id') is not None:
            self.id = m.get('Id')

        if m.get('LastActiveTime') is not None:
            self.last_active_time = m.get('LastActiveTime')

        return self

class GetFindingResponseBodyFindingFindingDetailExternalAccessDetail(DaraModel):
    def __init__(
        self,
        action: List[str] = None,
        condition: Dict[str, str] = None,
        is_public: bool = None,
        principal: Dict[str, str] = None,
        sources: List[main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSources] = None,
    ):
        # The list of actions that external principals are allowed to perform.
        self.action = action
        # The condition key-value pairs that restrict the actions external principals are allowed to perform.
        self.condition = condition
        # Indicates whether the resource is publicly accessible.
        self.is_public = is_public
        # The information about the authorized external principals.
        self.principal = principal
        # The list of details about the sharing sources that allow external access.
        self.sources = sources

    def validate(self):
        if self.sources:
            for v1 in self.sources:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.condition is not None:
            result['Condition'] = self.condition

        if self.is_public is not None:
            result['IsPublic'] = self.is_public

        if self.principal is not None:
            result['Principal'] = self.principal

        result['Sources'] = []
        if self.sources is not None:
            for k1 in self.sources:
                result['Sources'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('Condition') is not None:
            self.condition = m.get('Condition')

        if m.get('IsPublic') is not None:
            self.is_public = m.get('IsPublic')

        if m.get('Principal') is not None:
            self.principal = m.get('Principal')

        self.sources = []
        if m.get('Sources') is not None:
            for k1 in m.get('Sources'):
                temp_model = main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSources()
                self.sources.append(temp_model.from_map(k1))

        return self

class GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSources(DaraModel):
    def __init__(
        self,
        detail: main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSourcesDetail = None,
        type: str = None,
    ):
        # The details of the external access source.
        self.detail = detail
        # The type of the external access source.
        self.type = type

    def validate(self):
        if self.detail:
            self.detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.detail is not None:
            result['Detail'] = self.detail.to_map()

        if self.type is not None:
            result['Type'] = self.type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Detail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSourcesDetail()
            self.detail = temp_model.from_map(m.get('Detail'))

        if m.get('Type') is not None:
            self.type = m.get('Type')

        return self

class GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSourcesDetail(DaraModel):
    def __init__(
        self,
        access_point_detail: main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSourcesDetailAccessPointDetail = None,
        acl_detail: str = None,
    ):
        # The details of the Object Storage Service (OSS) access point.
        self.access_point_detail = access_point_detail
        # The ACL type. This field is populated when Type is set to BUCKET_ACL.
        self.acl_detail = acl_detail

    def validate(self):
        if self.access_point_detail:
            self.access_point_detail.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_detail is not None:
            result['AccessPointDetail'] = self.access_point_detail.to_map()

        if self.acl_detail is not None:
            result['AclDetail'] = self.acl_detail

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessPointDetail') is not None:
            temp_model = main_models.GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSourcesDetailAccessPointDetail()
            self.access_point_detail = temp_model.from_map(m.get('AccessPointDetail'))

        if m.get('AclDetail') is not None:
            self.acl_detail = m.get('AclDetail')

        return self

class GetFindingResponseBodyFindingFindingDetailExternalAccessDetailSourcesDetailAccessPointDetail(DaraModel):
    def __init__(
        self,
        access_point_arn: str = None,
    ):
        # The ARN of the OSS access point. This field is populated when Type is set to ACCESS_POINT.
        self.access_point_arn = access_point_arn

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.access_point_arn is not None:
            result['AccessPointArn'] = self.access_point_arn

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AccessPointArn') is not None:
            self.access_point_arn = m.get('AccessPointArn')

        return self

