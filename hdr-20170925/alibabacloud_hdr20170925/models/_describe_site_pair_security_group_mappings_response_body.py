# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_hdr20170925 import models as main_models
from darabonba.model import DaraModel

class DescribeSitePairSecurityGroupMappingsResponseBody(DaraModel):
    def __init__(
        self,
        code: str = None,
        message: str = None,
        request_id: str = None,
        security_group_mappings: main_models.DescribeSitePairSecurityGroupMappingsResponseBodySecurityGroupMappings = None,
        success: bool = None,
    ):
        # The return code. The value is 200 if the call is successful, or a numeric string corresponding to the error code if the call fails.
        self.code = code
        # The return message. The value is successful if the call is successful, or the error description if the call fails.
        self.message = message
        # The request ID. It is generated and passed through by the POP gateway for troubleshooting.
        self.request_id = request_id
        # The security group mappings.
        self.security_group_mappings = security_group_mappings
        # Indicates whether the call was successful. If the value is false, the gateway maps the Code and Message to an API error.
        self.success = success

    def validate(self):
        if self.security_group_mappings:
            self.security_group_mappings.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.code is not None:
            result['Code'] = self.code

        if self.message is not None:
            result['Message'] = self.message

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        if self.security_group_mappings is not None:
            result['SecurityGroupMappings'] = self.security_group_mappings.to_map()

        if self.success is not None:
            result['Success'] = self.success

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Code') is not None:
            self.code = m.get('Code')

        if m.get('Message') is not None:
            self.message = m.get('Message')

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        if m.get('SecurityGroupMappings') is not None:
            temp_model = main_models.DescribeSitePairSecurityGroupMappingsResponseBodySecurityGroupMappings()
            self.security_group_mappings = temp_model.from_map(m.get('SecurityGroupMappings'))

        if m.get('Success') is not None:
            self.success = m.get('Success')

        return self

class DescribeSitePairSecurityGroupMappingsResponseBodySecurityGroupMappings(DaraModel):
    def __init__(
        self,
        security_group_mapping: List[main_models.DescribeSitePairSecurityGroupMappingsResponseBodySecurityGroupMappingsSecurityGroupMapping] = None,
    ):
        # The list of security group mappings.
        self.security_group_mapping = security_group_mapping

    def validate(self):
        if self.security_group_mapping:
            for v1 in self.security_group_mapping:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['SecurityGroupMapping'] = []
        if self.security_group_mapping is not None:
            for k1 in self.security_group_mapping:
                result['SecurityGroupMapping'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.security_group_mapping = []
        if m.get('SecurityGroupMapping') is not None:
            for k1 in m.get('SecurityGroupMapping'):
                temp_model = main_models.DescribeSitePairSecurityGroupMappingsResponseBodySecurityGroupMappingsSecurityGroupMapping()
                self.security_group_mapping.append(temp_model.from_map(k1))

        return self

class DescribeSitePairSecurityGroupMappingsResponseBodySecurityGroupMappingsSecurityGroupMapping(DaraModel):
    def __init__(
        self,
        auto_sync_rule: bool = None,
        error_code: str = None,
        error_params: str = None,
        primary_infrastructure_id: str = None,
        primary_security_group_detail: str = None,
        primary_security_group_id: str = None,
        primary_security_group_name: str = None,
        secondary_infrastructure_id: str = None,
        secondary_security_group_detail: str = None,
        secondary_security_group_id: str = None,
        secondary_security_group_name: str = None,
        security_group_mapping_id: str = None,
        site_pair_id: str = None,
        status: str = None,
    ):
        # Specifies whether to automatically synchronize security group rules. If the value is true, changes to the rules at the primary site are automatically synchronized to the secondary site. Only the direction from the primary site to the secondary site is supported.
        self.auto_sync_rule = auto_sync_rule
        # The error code returned when the mapping is inconsistent. The value is an i18n error code key. This field is not returned by the current query operation.
        self.error_code = error_code
        # The parameters attached to the error code, in JSON string format, used to fill placeholders in the error message. This field is not returned by the current query operation.
        self.error_params = error_params
        # The infrastructure ID of the primary site. Used for non-cloud disaster recovery.
        self.primary_infrastructure_id = primary_infrastructure_id
        # The security group details of the primary site.
        self.primary_security_group_detail = primary_security_group_detail
        # The security group ID of the primary site.
        self.primary_security_group_id = primary_security_group_id
        # The security group name of the primary site.
        self.primary_security_group_name = primary_security_group_name
        # The infrastructure ID of the secondary site. Used for non-cloud disaster recovery.
        self.secondary_infrastructure_id = secondary_infrastructure_id
        # The security group details of the secondary site.
        self.secondary_security_group_detail = secondary_security_group_detail
        # The security group ID of the secondary site.
        self.secondary_security_group_id = secondary_security_group_id
        # The security group name of the secondary site.
        self.secondary_security_group_name = secondary_security_group_name
        # The security group mapping ID.
        self.security_group_mapping_id = security_group_mapping_id
        # The site pair ID.
        self.site_pair_id = site_pair_id
        # The mapping consistency status. Valid values:
        # - compliant: consistent
        # - notcompliant: inconsistent
        # - creating: creating
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_sync_rule is not None:
            result['AutoSyncRule'] = self.auto_sync_rule

        if self.error_code is not None:
            result['ErrorCode'] = self.error_code

        if self.error_params is not None:
            result['ErrorParams'] = self.error_params

        if self.primary_infrastructure_id is not None:
            result['PrimaryInfrastructureId'] = self.primary_infrastructure_id

        if self.primary_security_group_detail is not None:
            result['PrimarySecurityGroupDetail'] = self.primary_security_group_detail

        if self.primary_security_group_id is not None:
            result['PrimarySecurityGroupId'] = self.primary_security_group_id

        if self.primary_security_group_name is not None:
            result['PrimarySecurityGroupName'] = self.primary_security_group_name

        if self.secondary_infrastructure_id is not None:
            result['SecondaryInfrastructureId'] = self.secondary_infrastructure_id

        if self.secondary_security_group_detail is not None:
            result['SecondarySecurityGroupDetail'] = self.secondary_security_group_detail

        if self.secondary_security_group_id is not None:
            result['SecondarySecurityGroupId'] = self.secondary_security_group_id

        if self.secondary_security_group_name is not None:
            result['SecondarySecurityGroupName'] = self.secondary_security_group_name

        if self.security_group_mapping_id is not None:
            result['SecurityGroupMappingId'] = self.security_group_mapping_id

        if self.site_pair_id is not None:
            result['SitePairId'] = self.site_pair_id

        if self.status is not None:
            result['Status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoSyncRule') is not None:
            self.auto_sync_rule = m.get('AutoSyncRule')

        if m.get('ErrorCode') is not None:
            self.error_code = m.get('ErrorCode')

        if m.get('ErrorParams') is not None:
            self.error_params = m.get('ErrorParams')

        if m.get('PrimaryInfrastructureId') is not None:
            self.primary_infrastructure_id = m.get('PrimaryInfrastructureId')

        if m.get('PrimarySecurityGroupDetail') is not None:
            self.primary_security_group_detail = m.get('PrimarySecurityGroupDetail')

        if m.get('PrimarySecurityGroupId') is not None:
            self.primary_security_group_id = m.get('PrimarySecurityGroupId')

        if m.get('PrimarySecurityGroupName') is not None:
            self.primary_security_group_name = m.get('PrimarySecurityGroupName')

        if m.get('SecondaryInfrastructureId') is not None:
            self.secondary_infrastructure_id = m.get('SecondaryInfrastructureId')

        if m.get('SecondarySecurityGroupDetail') is not None:
            self.secondary_security_group_detail = m.get('SecondarySecurityGroupDetail')

        if m.get('SecondarySecurityGroupId') is not None:
            self.secondary_security_group_id = m.get('SecondarySecurityGroupId')

        if m.get('SecondarySecurityGroupName') is not None:
            self.secondary_security_group_name = m.get('SecondarySecurityGroupName')

        if m.get('SecurityGroupMappingId') is not None:
            self.security_group_mapping_id = m.get('SecurityGroupMappingId')

        if m.get('SitePairId') is not None:
            self.site_pair_id = m.get('SitePairId')

        if m.get('Status') is not None:
            self.status = m.get('Status')

        return self

