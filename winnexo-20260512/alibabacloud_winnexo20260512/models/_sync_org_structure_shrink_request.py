# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SyncOrgStructureShrinkRequest(DaraModel):
    def __init__(
        self,
        app_token: str = None,
        corp_id: str = None,
        departments_shrink: str = None,
        members_shrink: str = None,
        ops_user_code: str = None,
        ops_user_id: str = None,
        platform_type: str = None,
        sso_settings_id: str = None,
        sync_members: bool = None,
        tenant_id: str = None,
    ):
        # The platform application token issued by the console. If specified, the operation is performed as the user identified by opsUserId or opsUserCode.
        self.app_token = app_token
        # The enterprise identifier. The value must be the same as the corpId returned by listAvailableConfigs.
        # 
        # This parameter is required.
        self.corp_id = corp_id
        # The list of departments. The list must contain at least one root department.
        # 
        # This parameter is required.
        self.departments_shrink = departments_shrink
        # The list of members. This parameter is required when syncMembers is set to true.
        self.members_shrink = members_shrink
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). You must specify either this parameter or opsUserId. If both are specified, opsUserId takes precedence.
        self.ops_user_code = ops_user_code
        # The proxy user identifier value, which corresponds to the identifier configured in the application credentials (winnexo_uid, source_uid, or user attribute code). You must specify either this parameter or opsUserCode. If both are specified, opsUserId takes precedence.
        self.ops_user_id = ops_user_id
        # The platform type. Valid values: saml, oauth2, and custom.
        # 
        # This parameter is required.
        self.platform_type = platform_type
        # The SSO configuration ID. This parameter is optional for SAML and OAuth2. If not specified, it is automatically derived based on corpId. If multiple IdPs use the same corpId, you must explicitly specify this parameter. Otherwise, an AMBIGUOUS error is returned. This parameter is not required for custom.
        self.sso_settings_id = sso_settings_id
        # Specifies whether to synchronize member relationships. This parameter is forcibly set to false in custom mode.
        self.sync_members = sync_members
        # The tenant ID. This is a common parameter. If not specified, the default tenant of the caller is used.
        self.tenant_id = tenant_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_token is not None:
            result['appToken'] = self.app_token

        if self.corp_id is not None:
            result['corpId'] = self.corp_id

        if self.departments_shrink is not None:
            result['departments'] = self.departments_shrink

        if self.members_shrink is not None:
            result['members'] = self.members_shrink

        if self.ops_user_code is not None:
            result['opsUserCode'] = self.ops_user_code

        if self.ops_user_id is not None:
            result['opsUserId'] = self.ops_user_id

        if self.platform_type is not None:
            result['platformType'] = self.platform_type

        if self.sso_settings_id is not None:
            result['ssoSettingsId'] = self.sso_settings_id

        if self.sync_members is not None:
            result['syncMembers'] = self.sync_members

        if self.tenant_id is not None:
            result['tenantId'] = self.tenant_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('appToken') is not None:
            self.app_token = m.get('appToken')

        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')

        if m.get('departments') is not None:
            self.departments_shrink = m.get('departments')

        if m.get('members') is not None:
            self.members_shrink = m.get('members')

        if m.get('opsUserCode') is not None:
            self.ops_user_code = m.get('opsUserCode')

        if m.get('opsUserId') is not None:
            self.ops_user_id = m.get('opsUserId')

        if m.get('platformType') is not None:
            self.platform_type = m.get('platformType')

        if m.get('ssoSettingsId') is not None:
            self.sso_settings_id = m.get('ssoSettingsId')

        if m.get('syncMembers') is not None:
            self.sync_members = m.get('syncMembers')

        if m.get('tenantId') is not None:
            self.tenant_id = m.get('tenantId')

        return self

