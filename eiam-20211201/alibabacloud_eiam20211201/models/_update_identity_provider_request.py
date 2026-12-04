# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_eiam20211201 import models as main_models
from darabonba.model import DaraModel

class UpdateIdentityProviderRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        dingtalk_app_config: main_models.UpdateIdentityProviderRequestDingtalkAppConfig = None,
        identity_provider_id: str = None,
        identity_provider_name: str = None,
        instance_id: str = None,
        lark_config: main_models.UpdateIdentityProviderRequestLarkConfig = None,
        ldap_config: main_models.UpdateIdentityProviderRequestLdapConfig = None,
        logo_url: str = None,
        network_access_endpoint_id: str = None,
        oidc_config: main_models.UpdateIdentityProviderRequestOidcConfig = None,
        saml_config: main_models.UpdateIdentityProviderRequestSamlConfig = None,
        we_com_config: main_models.UpdateIdentityProviderRequestWeComConfig = None,
    ):
        # Ensures the idempotence of the request. The client generates this parameter value, which must be unique across different requests.
        self.client_token = client_token
        # The basic DingTalk configuration information.
        self.dingtalk_app_config = dingtalk_app_config
        # The identity provider ID.
        # 
        # This parameter is required.
        self.identity_provider_id = identity_provider_id
        # The identity provider name.
        self.identity_provider_name = identity_provider_name
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The Lark configuration information.
        self.lark_config = lark_config
        # The basic AD/LDAP information.
        self.ldap_config = ldap_config
        # The URL of the application logo.
        self.logo_url = logo_url
        # The network access endpoint ID.
        self.network_access_endpoint_id = network_access_endpoint_id
        # The OIDC configuration.
        self.oidc_config = oidc_config
        # The SAML IdP configuration.
        self.saml_config = saml_config
        # The basic WeCom configuration information.
        self.we_com_config = we_com_config

    def validate(self):
        if self.dingtalk_app_config:
            self.dingtalk_app_config.validate()
        if self.lark_config:
            self.lark_config.validate()
        if self.ldap_config:
            self.ldap_config.validate()
        if self.oidc_config:
            self.oidc_config.validate()
        if self.saml_config:
            self.saml_config.validate()
        if self.we_com_config:
            self.we_com_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.dingtalk_app_config is not None:
            result['DingtalkAppConfig'] = self.dingtalk_app_config.to_map()

        if self.identity_provider_id is not None:
            result['IdentityProviderId'] = self.identity_provider_id

        if self.identity_provider_name is not None:
            result['IdentityProviderName'] = self.identity_provider_name

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.lark_config is not None:
            result['LarkConfig'] = self.lark_config.to_map()

        if self.ldap_config is not None:
            result['LdapConfig'] = self.ldap_config.to_map()

        if self.logo_url is not None:
            result['LogoUrl'] = self.logo_url

        if self.network_access_endpoint_id is not None:
            result['NetworkAccessEndpointId'] = self.network_access_endpoint_id

        if self.oidc_config is not None:
            result['OidcConfig'] = self.oidc_config.to_map()

        if self.saml_config is not None:
            result['SamlConfig'] = self.saml_config.to_map()

        if self.we_com_config is not None:
            result['WeComConfig'] = self.we_com_config.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DingtalkAppConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestDingtalkAppConfig()
            self.dingtalk_app_config = temp_model.from_map(m.get('DingtalkAppConfig'))

        if m.get('IdentityProviderId') is not None:
            self.identity_provider_id = m.get('IdentityProviderId')

        if m.get('IdentityProviderName') is not None:
            self.identity_provider_name = m.get('IdentityProviderName')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('LarkConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestLarkConfig()
            self.lark_config = temp_model.from_map(m.get('LarkConfig'))

        if m.get('LdapConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestLdapConfig()
            self.ldap_config = temp_model.from_map(m.get('LdapConfig'))

        if m.get('LogoUrl') is not None:
            self.logo_url = m.get('LogoUrl')

        if m.get('NetworkAccessEndpointId') is not None:
            self.network_access_endpoint_id = m.get('NetworkAccessEndpointId')

        if m.get('OidcConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestOidcConfig()
            self.oidc_config = temp_model.from_map(m.get('OidcConfig'))

        if m.get('SamlConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestSamlConfig()
            self.saml_config = temp_model.from_map(m.get('SamlConfig'))

        if m.get('WeComConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestWeComConfig()
            self.we_com_config = temp_model.from_map(m.get('WeComConfig'))

        return self

class UpdateIdentityProviderRequestWeComConfig(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        authorize_callback_domain: str = None,
        contact_secret: str = None,
        corp_secret: str = None,
        trustable_domain: str = None,
    ):
        # The AgentId of the WeCom self-built application.
        self.agent_id = agent_id
        # The authorization callback domain.
        self.authorize_callback_domain = authorize_callback_domain
        # The WeCom address book secret.
        self.contact_secret = contact_secret
        # The CorpSecret of the WeCom self-built application.
        self.corp_secret = corp_secret
        # The trusted domain name.
        self.trustable_domain = trustable_domain

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.authorize_callback_domain is not None:
            result['AuthorizeCallbackDomain'] = self.authorize_callback_domain

        if self.contact_secret is not None:
            result['ContactSecret'] = self.contact_secret

        if self.corp_secret is not None:
            result['CorpSecret'] = self.corp_secret

        if self.trustable_domain is not None:
            result['TrustableDomain'] = self.trustable_domain

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('AuthorizeCallbackDomain') is not None:
            self.authorize_callback_domain = m.get('AuthorizeCallbackDomain')

        if m.get('ContactSecret') is not None:
            self.contact_secret = m.get('ContactSecret')

        if m.get('CorpSecret') is not None:
            self.corp_secret = m.get('CorpSecret')

        if m.get('TrustableDomain') is not None:
            self.trustable_domain = m.get('TrustableDomain')

        return self

class UpdateIdentityProviderRequestSamlConfig(DaraModel):
    def __init__(
        self,
        binding_method: str = None,
        certificates: List[main_models.UpdateIdentityProviderRequestSamlConfigCertificates] = None,
        id_pentity_id: str = None,
        id_psso_url: str = None,
        max_clock_skew: int = None,
        require_request_signed: bool = None,
        want_assertions_signed: bool = None,
        want_response_signed: bool = None,
    ):
        # The binding method.
        self.binding_method = binding_method
        # The list of certificates for the IdP.
        self.certificates = certificates
        # The entity ID of the IdP.
        self.id_pentity_id = id_pentity_id
        # The logon URL of the IdP.
        self.id_psso_url = id_psso_url
        # The maximum clock skew.
        self.max_clock_skew = max_clock_skew
        # Specifies whether to require requests to be signed.
        self.require_request_signed = require_request_signed
        # Specifies whether to require the external IdP to sign the assertion.
        self.want_assertions_signed = want_assertions_signed
        # Specifies whether to require the external IdP to sign the response.
        self.want_response_signed = want_response_signed

    def validate(self):
        if self.certificates:
            for v1 in self.certificates:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.binding_method is not None:
            result['BindingMethod'] = self.binding_method

        result['Certificates'] = []
        if self.certificates is not None:
            for k1 in self.certificates:
                result['Certificates'].append(k1.to_map() if k1 else None)

        if self.id_pentity_id is not None:
            result['IdPEntityId'] = self.id_pentity_id

        if self.id_psso_url is not None:
            result['IdPSsoUrl'] = self.id_psso_url

        if self.max_clock_skew is not None:
            result['MaxClockSkew'] = self.max_clock_skew

        if self.require_request_signed is not None:
            result['RequireRequestSigned'] = self.require_request_signed

        if self.want_assertions_signed is not None:
            result['WantAssertionsSigned'] = self.want_assertions_signed

        if self.want_response_signed is not None:
            result['WantResponseSigned'] = self.want_response_signed

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('BindingMethod') is not None:
            self.binding_method = m.get('BindingMethod')

        self.certificates = []
        if m.get('Certificates') is not None:
            for k1 in m.get('Certificates'):
                temp_model = main_models.UpdateIdentityProviderRequestSamlConfigCertificates()
                self.certificates.append(temp_model.from_map(k1))

        if m.get('IdPEntityId') is not None:
            self.id_pentity_id = m.get('IdPEntityId')

        if m.get('IdPSsoUrl') is not None:
            self.id_psso_url = m.get('IdPSsoUrl')

        if m.get('MaxClockSkew') is not None:
            self.max_clock_skew = m.get('MaxClockSkew')

        if m.get('RequireRequestSigned') is not None:
            self.require_request_signed = m.get('RequireRequestSigned')

        if m.get('WantAssertionsSigned') is not None:
            self.want_assertions_signed = m.get('WantAssertionsSigned')

        if m.get('WantResponseSigned') is not None:
            self.want_response_signed = m.get('WantResponseSigned')

        return self

class UpdateIdentityProviderRequestSamlConfigCertificates(DaraModel):
    def __init__(
        self,
        content: str = None,
    ):
        # The certificate content.
        self.content = content

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.content is not None:
            result['Content'] = self.content

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Content') is not None:
            self.content = m.get('Content')

        return self

class UpdateIdentityProviderRequestOidcConfig(DaraModel):
    def __init__(
        self,
        authn_param: main_models.UpdateIdentityProviderRequestOidcConfigAuthnParam = None,
        endpoint_config: main_models.UpdateIdentityProviderRequestOidcConfigEndpointConfig = None,
        grant_scopes: List[str] = None,
        grant_type: str = None,
        pkce_challenge_method: str = None,
        pkce_required: bool = None,
    ):
        # The OIDC client authentication configuration.
        self.authn_param = authn_param
        # The OIDC endpoint configuration.
        self.endpoint_config = endpoint_config
        # The list of OIDC grant scopes.
        self.grant_scopes = grant_scopes
        # The OIDC grant type.
        self.grant_type = grant_type
        # The PKCE algorithm. Valid values:
        # - S256: SHA-256.
        # 
        # - plain: Plaintext.
        self.pkce_challenge_method = pkce_challenge_method
        # Specifies whether to use PKCE in the authorization code mode.
        self.pkce_required = pkce_required

    def validate(self):
        if self.authn_param:
            self.authn_param.validate()
        if self.endpoint_config:
            self.endpoint_config.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authn_param is not None:
            result['AuthnParam'] = self.authn_param.to_map()

        if self.endpoint_config is not None:
            result['EndpointConfig'] = self.endpoint_config.to_map()

        if self.grant_scopes is not None:
            result['GrantScopes'] = self.grant_scopes

        if self.grant_type is not None:
            result['GrantType'] = self.grant_type

        if self.pkce_challenge_method is not None:
            result['PkceChallengeMethod'] = self.pkce_challenge_method

        if self.pkce_required is not None:
            result['PkceRequired'] = self.pkce_required

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthnParam') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestOidcConfigAuthnParam()
            self.authn_param = temp_model.from_map(m.get('AuthnParam'))

        if m.get('EndpointConfig') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestOidcConfigEndpointConfig()
            self.endpoint_config = temp_model.from_map(m.get('EndpointConfig'))

        if m.get('GrantScopes') is not None:
            self.grant_scopes = m.get('GrantScopes')

        if m.get('GrantType') is not None:
            self.grant_type = m.get('GrantType')

        if m.get('PkceChallengeMethod') is not None:
            self.pkce_challenge_method = m.get('PkceChallengeMethod')

        if m.get('PkceRequired') is not None:
            self.pkce_required = m.get('PkceRequired')

        return self

class UpdateIdentityProviderRequestOidcConfigEndpointConfig(DaraModel):
    def __init__(
        self,
        authorization_endpoint: str = None,
        issuer: str = None,
        jwks_uri: str = None,
        token_endpoint: str = None,
        userinfo_endpoint: str = None,
    ):
        # The OIDC authorization endpoint.
        self.authorization_endpoint = authorization_endpoint
        # The OIDC issuer information.
        self.issuer = issuer
        # The OIDC JWKS URI.
        self.jwks_uri = jwks_uri
        # The OIDC token endpoint.
        self.token_endpoint = token_endpoint
        # The OIDC userinfo endpoint.
        self.userinfo_endpoint = userinfo_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_endpoint is not None:
            result['AuthorizationEndpoint'] = self.authorization_endpoint

        if self.issuer is not None:
            result['Issuer'] = self.issuer

        if self.jwks_uri is not None:
            result['JwksUri'] = self.jwks_uri

        if self.token_endpoint is not None:
            result['TokenEndpoint'] = self.token_endpoint

        if self.userinfo_endpoint is not None:
            result['UserinfoEndpoint'] = self.userinfo_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthorizationEndpoint') is not None:
            self.authorization_endpoint = m.get('AuthorizationEndpoint')

        if m.get('Issuer') is not None:
            self.issuer = m.get('Issuer')

        if m.get('JwksUri') is not None:
            self.jwks_uri = m.get('JwksUri')

        if m.get('TokenEndpoint') is not None:
            self.token_endpoint = m.get('TokenEndpoint')

        if m.get('UserinfoEndpoint') is not None:
            self.userinfo_endpoint = m.get('UserinfoEndpoint')

        return self

class UpdateIdentityProviderRequestOidcConfigAuthnParam(DaraModel):
    def __init__(
        self,
        authn_method: str = None,
        client_secret: str = None,
    ):
        # The OIDC authentication method. Valid values:
        # 
        # - client_secret_basic
        # 
        # - client_secret_post
        self.authn_method = authn_method
        # The OIDC client secret.
        self.client_secret = client_secret

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authn_method is not None:
            result['AuthnMethod'] = self.authn_method

        if self.client_secret is not None:
            result['ClientSecret'] = self.client_secret

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AuthnMethod') is not None:
            self.authn_method = m.get('AuthnMethod')

        if m.get('ClientSecret') is not None:
            self.client_secret = m.get('ClientSecret')

        return self

class UpdateIdentityProviderRequestLdapConfig(DaraModel):
    def __init__(
        self,
        administrator_password: str = None,
        administrator_username: str = None,
        certificate_fingerprint_status: str = None,
        certificate_fingerprints: List[str] = None,
        ldap_protocol: str = None,
        ldap_server_host: str = None,
        ldap_server_port: int = None,
        start_tls_status: str = None,
    ):
        # The administrator password.
        self.administrator_password = administrator_password
        # The administrator username.
        self.administrator_username = administrator_username
        # Specifies whether to verify the certificate fingerprint. Valid values:
        # 
        # - disabled: Disabled.
        # 
        # - enabled: Enabled.
        self.certificate_fingerprint_status = certificate_fingerprint_status
        # The list of certificate fingerprints.
        self.certificate_fingerprints = certificate_fingerprints
        # The communication protocol.
        self.ldap_protocol = ldap_protocol
        # The server address.
        self.ldap_server_host = ldap_server_host
        # The port number.
        self.ldap_server_port = ldap_server_port
        # Specifies whether StartTLS is enabled. Valid values:
        # - disabled: Disabled.
        # 
        # - enabled: Enabled.
        self.start_tls_status = start_tls_status

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.administrator_password is not None:
            result['AdministratorPassword'] = self.administrator_password

        if self.administrator_username is not None:
            result['AdministratorUsername'] = self.administrator_username

        if self.certificate_fingerprint_status is not None:
            result['CertificateFingerprintStatus'] = self.certificate_fingerprint_status

        if self.certificate_fingerprints is not None:
            result['CertificateFingerprints'] = self.certificate_fingerprints

        if self.ldap_protocol is not None:
            result['LdapProtocol'] = self.ldap_protocol

        if self.ldap_server_host is not None:
            result['LdapServerHost'] = self.ldap_server_host

        if self.ldap_server_port is not None:
            result['LdapServerPort'] = self.ldap_server_port

        if self.start_tls_status is not None:
            result['StartTlsStatus'] = self.start_tls_status

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdministratorPassword') is not None:
            self.administrator_password = m.get('AdministratorPassword')

        if m.get('AdministratorUsername') is not None:
            self.administrator_username = m.get('AdministratorUsername')

        if m.get('CertificateFingerprintStatus') is not None:
            self.certificate_fingerprint_status = m.get('CertificateFingerprintStatus')

        if m.get('CertificateFingerprints') is not None:
            self.certificate_fingerprints = m.get('CertificateFingerprints')

        if m.get('LdapProtocol') is not None:
            self.ldap_protocol = m.get('LdapProtocol')

        if m.get('LdapServerHost') is not None:
            self.ldap_server_host = m.get('LdapServerHost')

        if m.get('LdapServerPort') is not None:
            self.ldap_server_port = m.get('LdapServerPort')

        if m.get('StartTlsStatus') is not None:
            self.start_tls_status = m.get('StartTlsStatus')

        return self

class UpdateIdentityProviderRequestLarkConfig(DaraModel):
    def __init__(
        self,
        app_id: str = None,
        app_secret: str = None,
        encrypt_key: str = None,
        verification_token: str = None,
    ):
        # The AppId of the Lark application.
        self.app_id = app_id
        # The AppSecret of the Lark application.
        self.app_secret = app_secret
        # The EncryptKey of the custom Lark application.
        self.encrypt_key = encrypt_key
        # The VerificationToken of the custom Lark application.
        self.verification_token = verification_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.app_id is not None:
            result['AppId'] = self.app_id

        if self.app_secret is not None:
            result['AppSecret'] = self.app_secret

        if self.encrypt_key is not None:
            result['EncryptKey'] = self.encrypt_key

        if self.verification_token is not None:
            result['VerificationToken'] = self.verification_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AppId') is not None:
            self.app_id = m.get('AppId')

        if m.get('AppSecret') is not None:
            self.app_secret = m.get('AppSecret')

        if m.get('EncryptKey') is not None:
            self.encrypt_key = m.get('EncryptKey')

        if m.get('VerificationToken') is not None:
            self.verification_token = m.get('VerificationToken')

        return self

class UpdateIdentityProviderRequestDingtalkAppConfig(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        app_key: str = None,
        app_secret: str = None,
        dingtalk_login_version: str = None,
        encrypt_key: str = None,
        verification_token: str = None,
    ):
        # The AgentId of the DingTalk first-party inbound application. This parameter is optional. If this parameter is not specified or is left empty, the original value is retained.
        self.agent_id = agent_id
        # The AppKey of the DingTalk first-party application.
        self.app_key = app_key
        # The AppSecret of the DingTalk first-party application.
        self.app_secret = app_secret
        # The DingTalk QR code logon version.
        self.dingtalk_login_version = dingtalk_login_version
        # The EncryptKey of the DingTalk application.
        self.encrypt_key = encrypt_key
        # The VerificationToken of the DingTalk application.
        self.verification_token = verification_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['AgentId'] = self.agent_id

        if self.app_key is not None:
            result['AppKey'] = self.app_key

        if self.app_secret is not None:
            result['AppSecret'] = self.app_secret

        if self.dingtalk_login_version is not None:
            result['DingtalkLoginVersion'] = self.dingtalk_login_version

        if self.encrypt_key is not None:
            result['EncryptKey'] = self.encrypt_key

        if self.verification_token is not None:
            result['VerificationToken'] = self.verification_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AgentId') is not None:
            self.agent_id = m.get('AgentId')

        if m.get('AppKey') is not None:
            self.app_key = m.get('AppKey')

        if m.get('AppSecret') is not None:
            self.app_secret = m.get('AppSecret')

        if m.get('DingtalkLoginVersion') is not None:
            self.dingtalk_login_version = m.get('DingtalkLoginVersion')

        if m.get('EncryptKey') is not None:
            self.encrypt_key = m.get('EncryptKey')

        if m.get('VerificationToken') is not None:
            self.verification_token = m.get('VerificationToken')

        return self

