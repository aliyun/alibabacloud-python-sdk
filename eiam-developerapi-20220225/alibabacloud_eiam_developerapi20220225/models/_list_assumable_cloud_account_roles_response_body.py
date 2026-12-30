# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam_developerapi20220225 import models as main_models
from darabonba.model import DaraModel

class ListAssumableCloudAccountRolesResponseBody(DaraModel):
    def __init__(
        self,
        entities: List[main_models.ListAssumableCloudAccountRolesResponseBodyEntities] = None,
        max_results: int = None,
        next_token: str = None,
        total_count: int = None,
    ):
        # The list of cloud roles on the current page. An empty array is returned if no matching roles are found.
        self.entities = entities
        # The maximum number of roles to return per page. The actual number of roles returned on the current page is subject to the length of entities.
        self.max_results = max_results
        # The pagination token for the next page. If this field is empty or not returned, it indicates that the last page has been reached.
        self.next_token = next_token
        # The total number of records that meet the query conditions. For merged queries, this is the number of deduplicated roles.
        self.total_count = total_count

    def validate(self):
        if self.entities:
            for v1 in self.entities:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['entities'] = []
        if self.entities is not None:
            for k1 in self.entities:
                result['entities'].append(k1.to_map() if k1 else None)

        if self.max_results is not None:
            result['maxResults'] = self.max_results

        if self.next_token is not None:
            result['nextToken'] = self.next_token

        if self.total_count is not None:
            result['totalCount'] = self.total_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.entities = []
        if m.get('entities') is not None:
            for k1 in m.get('entities'):
                temp_model = main_models.ListAssumableCloudAccountRolesResponseBodyEntities()
                self.entities.append(temp_model.from_map(k1))

        if m.get('maxResults') is not None:
            self.max_results = m.get('maxResults')

        if m.get('nextToken') is not None:
            self.next_token = m.get('nextToken')

        if m.get('totalCount') is not None:
            self.total_count = m.get('totalCount')

        return self

class ListAssumableCloudAccountRolesResponseBodyEntities(DaraModel):
    def __init__(
        self,
        cloud_account_description: str = None,
        cloud_account_id: str = None,
        cloud_account_name: str = None,
        cloud_account_role_description: str = None,
        cloud_account_role_external_id: str = None,
        cloud_account_role_id: str = None,
        cloud_account_role_name: str = None,
        cloud_account_vendor_type: str = None,
        cloud_permission_template_description: str = None,
        cloud_permission_template_id: str = None,
        cloud_permission_template_name: str = None,
        created_by_permission_template: bool = None,
        status: str = None,
    ):
        # The description of the managed cloud account. This field is empty if the description is not configured or obtained.
        self.cloud_account_description = cloud_account_description
        # The ID of the managed cloud account in IDaaS. This is different from the account identifier assigned by the cloud provider.
        self.cloud_account_id = cloud_account_id
        # The name of the managed cloud account configured in IDaaS. This field is empty if the name is not obtained.
        self.cloud_account_name = cloud_account_name
        # The description of the cloud role itself, which is independent of the permission template description. This field is empty if the description is not configured or obtained.
        self.cloud_account_role_description = cloud_account_role_description
        # The unique identifier of the role on the cloud provider side. For Alibaba Cloud RAM roles, the role ARN is returned. Pass this value as is when exchanging for temporary access credentials.
        self.cloud_account_role_external_id = cloud_account_role_external_id
        # The ID of the cloud role in IDaaS. This field is used for deduplication during merged queries.
        self.cloud_account_role_id = cloud_account_role_id
        # The name of the cloud role.
        self.cloud_account_role_name = cloud_account_role_name
        # The cloud provider to which the cloud account belongs. For example, alibaba_cloud indicates Alibaba Cloud, aws indicates AWS, and tencent_cloud indicates Tencent Cloud.
        self.cloud_account_vendor_type = cloud_account_vendor_type
        # The description of the permission template associated with the role. This field is empty if the description is not configured or obtained.
        self.cloud_permission_template_description = cloud_permission_template_description
        # The ID of the permission template associated with the role. This field is empty if no template is associated or the association information is not obtained. An associated template does not mean that the current principal obtained authorization through this template.
        self.cloud_permission_template_id = cloud_permission_template_id
        # The name of the permission template associated with the role. This field is empty if no template is associated or the name is not obtained.
        self.cloud_permission_template_name = cloud_permission_template_name
        # Specifies whether the role is created by a permission template. true indicates that the role is created by a template, and false indicates that it is not. If this field is not returned or is empty, the creation method is unknown. This field cannot be used to determine how the current principal obtained the authorization.
        self.created_by_permission_template = created_by_permission_template
        # The status of the cloud role. enabled indicates that the role is enabled, and disabled indicates that the role is disabled. Disabled roles may appear in the list but cannot be used for credential exchange.
        self.status = status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cloud_account_description is not None:
            result['cloudAccountDescription'] = self.cloud_account_description

        if self.cloud_account_id is not None:
            result['cloudAccountId'] = self.cloud_account_id

        if self.cloud_account_name is not None:
            result['cloudAccountName'] = self.cloud_account_name

        if self.cloud_account_role_description is not None:
            result['cloudAccountRoleDescription'] = self.cloud_account_role_description

        if self.cloud_account_role_external_id is not None:
            result['cloudAccountRoleExternalId'] = self.cloud_account_role_external_id

        if self.cloud_account_role_id is not None:
            result['cloudAccountRoleId'] = self.cloud_account_role_id

        if self.cloud_account_role_name is not None:
            result['cloudAccountRoleName'] = self.cloud_account_role_name

        if self.cloud_account_vendor_type is not None:
            result['cloudAccountVendorType'] = self.cloud_account_vendor_type

        if self.cloud_permission_template_description is not None:
            result['cloudPermissionTemplateDescription'] = self.cloud_permission_template_description

        if self.cloud_permission_template_id is not None:
            result['cloudPermissionTemplateId'] = self.cloud_permission_template_id

        if self.cloud_permission_template_name is not None:
            result['cloudPermissionTemplateName'] = self.cloud_permission_template_name

        if self.created_by_permission_template is not None:
            result['createdByPermissionTemplate'] = self.created_by_permission_template

        if self.status is not None:
            result['status'] = self.status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('cloudAccountDescription') is not None:
            self.cloud_account_description = m.get('cloudAccountDescription')

        if m.get('cloudAccountId') is not None:
            self.cloud_account_id = m.get('cloudAccountId')

        if m.get('cloudAccountName') is not None:
            self.cloud_account_name = m.get('cloudAccountName')

        if m.get('cloudAccountRoleDescription') is not None:
            self.cloud_account_role_description = m.get('cloudAccountRoleDescription')

        if m.get('cloudAccountRoleExternalId') is not None:
            self.cloud_account_role_external_id = m.get('cloudAccountRoleExternalId')

        if m.get('cloudAccountRoleId') is not None:
            self.cloud_account_role_id = m.get('cloudAccountRoleId')

        if m.get('cloudAccountRoleName') is not None:
            self.cloud_account_role_name = m.get('cloudAccountRoleName')

        if m.get('cloudAccountVendorType') is not None:
            self.cloud_account_vendor_type = m.get('cloudAccountVendorType')

        if m.get('cloudPermissionTemplateDescription') is not None:
            self.cloud_permission_template_description = m.get('cloudPermissionTemplateDescription')

        if m.get('cloudPermissionTemplateId') is not None:
            self.cloud_permission_template_id = m.get('cloudPermissionTemplateId')

        if m.get('cloudPermissionTemplateName') is not None:
            self.cloud_permission_template_name = m.get('cloudPermissionTemplateName')

        if m.get('createdByPermissionTemplate') is not None:
            self.created_by_permission_template = m.get('createdByPermissionTemplate')

        if m.get('status') is not None:
            self.status = m.get('status')

        return self

