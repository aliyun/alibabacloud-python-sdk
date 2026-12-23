# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_clickhouse20230522 import models as main_models
from darabonba.model import DaraModel

class DescribeLangfuseSSOSettingsResponseBody(DaraModel):
    def __init__(
        self,
        data: main_models.DescribeLangfuseSSOSettingsResponseBodyData = None,
        request_id: str = None,
    ):
        # The returned data.
        self.data = data
        # The request ID.
        self.request_id = request_id

    def validate(self):
        if self.data:
            self.data.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.data is not None:
            result['Data'] = self.data.to_map()

        if self.request_id is not None:
            result['RequestId'] = self.request_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Data') is not None:
            temp_model = main_models.DescribeLangfuseSSOSettingsResponseBodyData()
            self.data = temp_model.from_map(m.get('Data'))

        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        return self

class DescribeLangfuseSSOSettingsResponseBodyData(DaraModel):
    def __init__(
        self,
        sso_configs: List[main_models.DescribeLangfuseSSOSettingsResponseBodyDataSsoConfigs] = None,
    ):
        # The list of SSO configurations.
        self.sso_configs = sso_configs

    def validate(self):
        if self.sso_configs:
            for v1 in self.sso_configs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['SsoConfigs'] = []
        if self.sso_configs is not None:
            for k1 in self.sso_configs:
                result['SsoConfigs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.sso_configs = []
        if m.get('SsoConfigs') is not None:
            for k1 in m.get('SsoConfigs'):
                temp_model = main_models.DescribeLangfuseSSOSettingsResponseBodyDataSsoConfigs()
                self.sso_configs.append(temp_model.from_map(k1))

        return self

class DescribeLangfuseSSOSettingsResponseBodyDataSsoConfigs(DaraModel):
    def __init__(
        self,
        auth_allow_account_linking: str = None,
        auth_checks: str = None,
        auth_domains_with_ssoenforcement: str = None,
        auth_type: str = None,
        auth_url: str = None,
        client_auth_method: str = None,
        client_id: str = None,
        email_claim: str = None,
        enable_ssoauth: str = None,
        id_token: str = None,
        issuer: str = None,
        name_claim: str = None,
        scope: str = None,
        sso_config_id: str = None,
        sso_config_name: str = None,
        sub_claim: str = None,
        token_url: str = None,
        user_info_url: str = None,
    ):
        # Indicates whether accounts registered with the same email address through different methods can be merged into a single account.
        self.auth_allow_account_linking = auth_allow_account_linking
        # The authentication check parameter of the SSO configuration. Valid values: pkce, state, nonce, and none. Separate multiple values with commas (,).
        self.auth_checks = auth_checks
        # The email address domains that require SSO logon. Separate multiple domains with commas (,).
        self.auth_domains_with_ssoenforcement = auth_domains_with_ssoenforcement
        # The SSO authentication type. Valid values:
        # - **OIDC**
        # - **OAUTH**
        self.auth_type = auth_type
        # The Auth URL parameter of the SSO configuration.
        self.auth_url = auth_url
        # The client authentication method parameter of the SSO configuration. Valid values: client_secret_basic and client_secret_post.
        self.client_auth_method = client_auth_method
        # The Client ID parameter of the SSO configuration.
        self.client_id = client_id
        # The parameter in the response from the SSO endpoint used to retrieve the user\"s email address.
        self.email_claim = email_claim
        # Indicates whether logon through this SSO configuration is enabled.
        self.enable_ssoauth = enable_ssoauth
        # Indicates whether the ID token is used. This parameter must be set to true for OIDC SSO logon.
        self.id_token = id_token
        # The Issuer URL parameter of the SSO configuration.
        self.issuer = issuer
        # The parameter in the response from the SSO endpoint used to retrieve the username.
        self.name_claim = name_claim
        # The scope parameter of the SSO configuration. Separate multiple values with spaces.
        self.scope = scope
        # The ID of the SSO configuration.
        self.sso_config_id = sso_config_id
        # The name of the SSO configuration. This name is displayed on the Langfuse UI logon page.
        self.sso_config_name = sso_config_name
        # The parameter in the response from the SSO endpoint used to retrieve the unique ID of the user.
        self.sub_claim = sub_claim
        # The Token URL parameter of the SSO configuration.
        self.token_url = token_url
        # The User Info URL parameter of the SSO configuration.
        self.user_info_url = user_info_url

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auth_allow_account_linking is not None:
            result['AuthAllowAccountLinking'] = self.auth_allow_account_linking

        if self.auth_checks is not None:
            result['AuthChecks'] = self.auth_checks

        if self.auth_domains_with_ssoenforcement is not None:
            result['AuthDomainsWithSSOEnforcement'] = self.auth_domains_with_ssoenforcement

        if self.auth_type is not None:
            result['AuthType'] = self.auth_type

        if self.auth_url is not None:
            result['AuthUrl'] = self.auth_url

        if self.client_auth_method is not None:
            result['ClientAuthMethod'] = self.client_auth_method

        if self.client_id is not None:
            result['ClientID'] = self.client_id

        if self.email_claim is not None:
            result['EmailClaim'] = self.email_claim

        if self.enable_ssoauth is not None:
            result['EnableSSOAuth'] = self.enable_ssoauth

        if self.id_token is not None:
            result['IdToken'] = self.id_token

        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.name_claim is not None:
            result['NameClaim'] = self.name_claim

        if self.scope is not None:
            result['Scope'] = self.scope

        if self.sso_config_id is not None:
            result['SsoConfigId'] = self.sso_config_id

        if self.sso_config_name is not None:
            result['SsoConfigName'] = self.sso_config_name

        if self.sub_claim is not None:
            result['SubClaim'] = self.sub_claim

        if self.token_url is not None:
            result['TokenUrl'] = self.token_url

        if self.user_info_url is not None:
            result['UserInfoUrl'] = self.user_info_url

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthAllowAccountLinking') is not None:
            self.auth_allow_account_linking = m.get('AuthAllowAccountLinking')

        if m.get('AuthChecks') is not None:
            self.auth_checks = m.get('AuthChecks')

        if m.get('AuthDomainsWithSSOEnforcement') is not None:
            self.auth_domains_with_ssoenforcement = m.get('AuthDomainsWithSSOEnforcement')

        if m.get('AuthType') is not None:
            self.auth_type = m.get('AuthType')

        if m.get('AuthUrl') is not None:
            self.auth_url = m.get('AuthUrl')

        if m.get('ClientAuthMethod') is not None:
            self.client_auth_method = m.get('ClientAuthMethod')

        if m.get('ClientID') is not None:
            self.client_id = m.get('ClientID')

        if m.get('EmailClaim') is not None:
            self.email_claim = m.get('EmailClaim')

        if m.get('EnableSSOAuth') is not None:
            self.enable_ssoauth = m.get('EnableSSOAuth')

        if m.get('IdToken') is not None:
            self.id_token = m.get('IdToken')

        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('NameClaim') is not None:
            self.name_claim = m.get('NameClaim')

        if m.get('Scope') is not None:
            self.scope = m.get('Scope')

        if m.get('SsoConfigId') is not None:
            self.sso_config_id = m.get('SsoConfigId')

        if m.get('SsoConfigName') is not None:
            self.sso_config_name = m.get('SsoConfigName')

        if m.get('SubClaim') is not None:
            self.sub_claim = m.get('SubClaim')

        if m.get('TokenUrl') is not None:
            self.token_url = m.get('TokenUrl')

        if m.get('UserInfoUrl') is not None:
            self.user_info_url = m.get('UserInfoUrl')

        return self

