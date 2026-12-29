# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateIdentityProviderRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateIdentityProviderRequestBody = None,
    ):
        # Submit business parameters as described in this operation. The body parameters of public APIs are mapped to the backend wrapper by the gateway. Do not mix them with the backend direct connection body wrapper.
        self.body = body

    def validate(self):
        if self.body:
            self.body.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.body is not None:
            result['body'] = self.body.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UpdateIdentityProviderRequestBody(DaraModel):
    def __init__(
        self,
        login_enabled: bool = None,
        metadata: main_models.UpdateIdentityProviderRequestBodyMetadata = None,
        oidc: main_models.UpdateIdentityProviderRequestBodyOidc = None,
        protocol: str = None,
        saml: main_models.UpdateIdentityProviderRequestBodySaml = None,
        sync_enabled: bool = None,
        sync_scope: main_models.UpdateIdentityProviderRequestBodySyncScope = None,
    ):
        # Specifies whether to allow members to log on through the configured identity provider. Before CustomSSO is enabled, a valid SAML or OIDC configuration must be saved. Disabling logon retains the existing configuration, which is not equivalent to disabling SCIM synchronization. In the event of an asynchronous failure, this expected value does not indicate that it has taken effect upstream.
        self.login_enabled = login_enabled
        # The vendor configurations for DingTalk, Lark, and WeCom support partial updates: omitted fields retain the saved values, and the submitted values must not be null, empty strings, or blank strings. The complete configuration is verified after merging. CustomSSO updates use the protocol and the corresponding saml or oidc configuration, and do not accept this field. The returned value does not contain vendor keys.
        self.metadata = metadata
        # The OIDC logon configuration for CustomSSO. This configuration is mutually exclusive with the SAML configuration. It is used to configure an external IdP and does not support SCIM-based user synchronization. The client secret and private key are used only as sensitive inputs and are not returned in the response.
        self.oidc = oidc
        # The logon protocol for CustomSSO. SAML and OIDC are supported. When you submit the protocol configuration, use the protocol value corresponding to saml or oidc. You can omit this parameter if you only modify loginEnabled. DingTalk and Lark do not accept this field.
        self.protocol = protocol
        # The SAML configuration for CustomSSO. Choose either metadataXml or the four manual entry fields: entityId, loginUrl, bindingType, and x509Certificates. If not submitted, the existing configuration is retained. DingTalk and Lark do not accept this field.
        self.saml = saml
        # Specifies whether to enable directory synchronization. If omitted, the original value is retained. For DingTalk and Lark, this switch controls the incremental synchronization of subsequent directory change events. For WeCom, enabling it for the first time triggers a full synchronization. To receive subsequent incremental events, you must configure directory callbacks. CustomSSO does not accept this field. You must use UpdateIdentityProviderSCIM.
        self.sync_enabled = sync_enabled
        # Only DingTalk and Lark support setting the synchronization scope. Omit this field for WeCom. If omitted or set to null during an update, the original scope is retained. Saving the scope does not automatically execute a full synchronization.
        self.sync_scope = sync_scope

    def validate(self):
        if self.metadata:
            self.metadata.validate()
        if self.oidc:
            self.oidc.validate()
        if self.saml:
            self.saml.validate()
        if self.sync_scope:
            self.sync_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.login_enabled is not None:
            result['loginEnabled'] = self.login_enabled

        if self.metadata is not None:
            result['metadata'] = self.metadata.to_map()

        if self.oidc is not None:
            result['oidc'] = self.oidc.to_map()

        if self.protocol is not None:
            result['protocol'] = self.protocol

        if self.saml is not None:
            result['saml'] = self.saml.to_map()

        if self.sync_enabled is not None:
            result['syncEnabled'] = self.sync_enabled

        if self.sync_scope is not None:
            result['syncScope'] = self.sync_scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('loginEnabled') is not None:
            self.login_enabled = m.get('loginEnabled')

        if m.get('metadata') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestBodyMetadata()
            self.metadata = temp_model.from_map(m.get('metadata'))

        if m.get('oidc') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestBodyOidc()
            self.oidc = temp_model.from_map(m.get('oidc'))

        if m.get('protocol') is not None:
            self.protocol = m.get('protocol')

        if m.get('saml') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestBodySaml()
            self.saml = temp_model.from_map(m.get('saml'))

        if m.get('syncEnabled') is not None:
            self.sync_enabled = m.get('syncEnabled')

        if m.get('syncScope') is not None:
            temp_model = main_models.UpdateIdentityProviderRequestBodySyncScope()
            self.sync_scope = temp_model.from_map(m.get('syncScope'))

        return self

class UpdateIdentityProviderRequestBodySyncScope(DaraModel):
    def __init__(
        self,
        department_ids: List[str] = None,
        mode: str = None,
    ):
        # For SelectedDepartments, it must contain at least one non-empty department ID, which should be obtained from ListIdentityProviderDepartments. For AllAuthorized, pass an empty array or omit it.
        self.department_ids = department_ids
        # AllAuthorized: the full authorization scope, subject to the application directory authorization limits. SelectedDepartments: the selected departments and all their sub-departments. When you explicitly submit syncScope, you must provide a valid mode, which is verified by the backend.
        self.mode = mode

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.department_ids is not None:
            result['departmentIds'] = self.department_ids

        if self.mode is not None:
            result['mode'] = self.mode

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('departmentIds') is not None:
            self.department_ids = m.get('departmentIds')

        if m.get('mode') is not None:
            self.mode = m.get('mode')

        return self

class UpdateIdentityProviderRequestBodySaml(DaraModel):
    def __init__(
        self,
        binding_type: str = None,
        entity_id: str = None,
        jit_provision_enabled: bool = None,
        login_url: str = None,
        metadata_xml: str = None,
        x_509certificates: List[str] = None,
    ):
        # HTTP-Redirect or HTTP-POST. Required for manual entry. The query returns the short name.
        self.binding_type = binding_type
        # Required for manual entry. It must be non-empty and up to 2,048 characters in length. The existing configuration does not support replacement. It is different from our Entity ID queried by the SP.
        self.entity_id = entity_id
        # Specifies whether to trigger automatic creation of a user when the user performs logon through SAML for the first time (JIT). A value of true enables the feature, and a value of false triggers shutdown. You can enable it directly during the initial configuration. If omitted, the default value is false. If omitted during an update, the original value is retained. JIT and SCIM synchronization are mutually exclusive. The shutdown of JIT retains the created users.
        self.jit_provision_enabled = jit_provision_enabled
        # Required for manual entry. It must be an absolute HTTPS URL and must not contain user credentials or fragments.
        self.login_url = login_url
        # The input is the XML text of a single IdP EntityDescriptor, up to 1 MiB in size. It is not a URL or file path. It is mutually exclusive with the four manual entry fields. DTD and external entities are prohibited. If both SSO bindings are declared at the same time, HTTP-POST takes precedence.
        self.metadata_xml = metadata_xml
        # Required for manual entry. It must be a non-empty array using PEM X.509 certificate text. The current validity period is verified. Up to two certificates are allowed after deduplication.
        self.x_509certificates = x_509certificates

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.binding_type is not None:
            result['bindingType'] = self.binding_type

        if self.entity_id is not None:
            result['entityId'] = self.entity_id

        if self.jit_provision_enabled is not None:
            result['jitProvisionEnabled'] = self.jit_provision_enabled

        if self.login_url is not None:
            result['loginUrl'] = self.login_url

        if self.metadata_xml is not None:
            result['metadataXml'] = self.metadata_xml

        if self.x_509certificates is not None:
            result['x509Certificates'] = self.x_509certificates

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bindingType') is not None:
            self.binding_type = m.get('bindingType')

        if m.get('entityId') is not None:
            self.entity_id = m.get('entityId')

        if m.get('jitProvisionEnabled') is not None:
            self.jit_provision_enabled = m.get('jitProvisionEnabled')

        if m.get('loginUrl') is not None:
            self.login_url = m.get('loginUrl')

        if m.get('metadataXml') is not None:
            self.metadata_xml = m.get('metadataXml')

        if m.get('x509Certificates') is not None:
            self.x_509certificates = m.get('x509Certificates')

        return self

class UpdateIdentityProviderRequestBodyOidc(DaraModel):
    def __init__(
        self,
        authorization_endpoint: str = None,
        client_auth_method: str = None,
        client_id: str = None,
        client_private_key: str = None,
        client_secret: str = None,
        discovery_endpoint: str = None,
        issuer: str = None,
        jit_provision_enabled: bool = None,
        jwks_uri: str = None,
        pkce_required: bool = None,
        scopes: List[str] = None,
        sso_mapping_claim: str = None,
        token_endpoint: str = None,
        userinfo_endpoint: str = None,
    ):
        # The authorization endpoint.
        self.authorization_endpoint = authorization_endpoint
        # The client authentication method.
        self.client_auth_method = client_auth_method
        # The client ID of the external IdP.
        self.client_id = client_id
        # The client private key of the external IdP.
        self.client_private_key = client_private_key
        # The client secret of the external IdP.
        self.client_secret = client_secret
        # The OIDC discovery endpoint.
        self.discovery_endpoint = discovery_endpoint
        # The issuer identifier of the OIDC identity provider. This value must match the iss claim in the ID token.
        self.issuer = issuer
        # Specifies whether to enable the automatic creation of a user upon the first OIDC logon (JIT). Valid values: true (enabled) and false (shutdown). Default value: false. If you do not specify this parameter during the initial configuration, the default value is used. If you do not specify this parameter during an update, the original value is retained. JIT is mutually exclusive with SCIM synchronization. JIT shutdown retains the users that have already been created.
        self.jit_provision_enabled = jit_provision_enabled
        # The JWKS URI.
        self.jwks_uri = jwks_uri
        # Specifies whether to enable Proof Key for Code Exchange (PKCE).
        self.pkce_required = pkce_required
        # The list of scopes for the OIDC logon request. The list must include openid. You can add profile and email as needed.
        self.scopes = scopes
        # The name of the ID token claim used to associate the OIDC logon user with an existing synchronized user. The value of this claim must match the externalId of the SCIM user. For example, for Microsoft Entra ID, you can use oid and map the SCIM externalId to the objectId of the user.
        self.sso_mapping_claim = sso_mapping_claim
        # The token endpoint.
        self.token_endpoint = token_endpoint
        # The UserInfo endpoint.
        self.userinfo_endpoint = userinfo_endpoint

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_endpoint is not None:
            result['authorizationEndpoint'] = self.authorization_endpoint

        if self.client_auth_method is not None:
            result['clientAuthMethod'] = self.client_auth_method

        if self.client_id is not None:
            result['clientId'] = self.client_id

        if self.client_private_key is not None:
            result['clientPrivateKey'] = self.client_private_key

        if self.client_secret is not None:
            result['clientSecret'] = self.client_secret

        if self.discovery_endpoint is not None:
            result['discoveryEndpoint'] = self.discovery_endpoint

        if self.issuer is not None:
            result['issuer'] = self.issuer

        if self.jit_provision_enabled is not None:
            result['jitProvisionEnabled'] = self.jit_provision_enabled

        if self.jwks_uri is not None:
            result['jwksUri'] = self.jwks_uri

        if self.pkce_required is not None:
            result['pkceRequired'] = self.pkce_required

        if self.scopes is not None:
            result['scopes'] = self.scopes

        if self.sso_mapping_claim is not None:
            result['ssoMappingClaim'] = self.sso_mapping_claim

        if self.token_endpoint is not None:
            result['tokenEndpoint'] = self.token_endpoint

        if self.userinfo_endpoint is not None:
            result['userinfoEndpoint'] = self.userinfo_endpoint

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authorizationEndpoint') is not None:
            self.authorization_endpoint = m.get('authorizationEndpoint')

        if m.get('clientAuthMethod') is not None:
            self.client_auth_method = m.get('clientAuthMethod')

        if m.get('clientId') is not None:
            self.client_id = m.get('clientId')

        if m.get('clientPrivateKey') is not None:
            self.client_private_key = m.get('clientPrivateKey')

        if m.get('clientSecret') is not None:
            self.client_secret = m.get('clientSecret')

        if m.get('discoveryEndpoint') is not None:
            self.discovery_endpoint = m.get('discoveryEndpoint')

        if m.get('issuer') is not None:
            self.issuer = m.get('issuer')

        if m.get('jitProvisionEnabled') is not None:
            self.jit_provision_enabled = m.get('jitProvisionEnabled')

        if m.get('jwksUri') is not None:
            self.jwks_uri = m.get('jwksUri')

        if m.get('pkceRequired') is not None:
            self.pkce_required = m.get('pkceRequired')

        if m.get('scopes') is not None:
            self.scopes = m.get('scopes')

        if m.get('ssoMappingClaim') is not None:
            self.sso_mapping_claim = m.get('ssoMappingClaim')

        if m.get('tokenEndpoint') is not None:
            self.token_endpoint = m.get('tokenEndpoint')

        if m.get('userinfoEndpoint') is not None:
            self.userinfo_endpoint = m.get('userinfoEndpoint')

        return self

class UpdateIdentityProviderRequestBodyMetadata(DaraModel):
    def __init__(
        self,
        agent_id: str = None,
        app_id: str = None,
        app_key: str = None,
        app_secret: str = None,
        callback_token: str = None,
        contact_sync_secret: str = None,
        corp_id: str = None,
        encoding_aes_key: str = None,
        encrypt_key: str = None,
        proxy_url: str = None,
        verification_token: str = None,
    ):
        # The AgentId on the details page of the WeCom self-built application. Pass it as a string. If omitted, the saved value is used.
        self.agent_id = agent_id
        # The Lark App ID. You can omit it during an update to retain the saved value. The merged Lark configuration of the old and new values must contain this item.
        self.app_id = app_id
        # The DingTalk AppKey. You can omit it during an update to retain the saved value. The merged DingTalk configuration of the old and new values must contain this item.
        self.app_key = app_key
        # The vendor application secret. If omitted during an update, the saved value is retained. You can submit this field separately to update the secret. The explicit value must not be empty. It is sensitive input and is not echoed in the response.
        self.app_secret = app_secret
        # When you configure incremental synchronization, enter the token of the WeCom directory event receiving server to verify the callback signature. If omitted, the saved value is used. It is not echoed in the response.
        self.callback_token = callback_token
        # The secret in "Management Tools > Directory Synchronization" of WeCom. Configure it separately from the secret of the self-built application. If omitted, the saved value is used. It is not echoed in the response.
        self.contact_sync_secret = contact_sync_secret
        # The enterprise ID for DingTalk or WeCom. If omitted, the saved value is used. The merged configuration must contain this item.
        self.corp_id = corp_id
        # When you configure incremental synchronization, enter the 43-character EncodingAESKey in the same server configuration to decrypt callback messages. If omitted, the saved value is used. It is not echoed in the response.
        self.encoding_aes_key = encoding_aes_key
        # Required when synchronization is enabled for DingTalk and Lark. It is sensitive input and is unrelated to the SCIM token.
        self.encrypt_key = encrypt_key
        # The HTTP or HTTPS base URL used to proxy WeCom API requests. We recommend that you use HTTPS, such as `https://proxy.example.com`. Do not enter the directory callback path. If omitted, the saved value is used.
        self.proxy_url = proxy_url
        # Required when synchronization is enabled for DingTalk and Lark. It is sensitive input and is unrelated to the SCIM token.
        self.verification_token = verification_token

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.agent_id is not None:
            result['agentId'] = self.agent_id

        if self.app_id is not None:
            result['appId'] = self.app_id

        if self.app_key is not None:
            result['appKey'] = self.app_key

        if self.app_secret is not None:
            result['appSecret'] = self.app_secret

        if self.callback_token is not None:
            result['callbackToken'] = self.callback_token

        if self.contact_sync_secret is not None:
            result['contactSyncSecret'] = self.contact_sync_secret

        if self.corp_id is not None:
            result['corpId'] = self.corp_id

        if self.encoding_aes_key is not None:
            result['encodingAesKey'] = self.encoding_aes_key

        if self.encrypt_key is not None:
            result['encryptKey'] = self.encrypt_key

        if self.proxy_url is not None:
            result['proxyUrl'] = self.proxy_url

        if self.verification_token is not None:
            result['verificationToken'] = self.verification_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('agentId') is not None:
            self.agent_id = m.get('agentId')

        if m.get('appId') is not None:
            self.app_id = m.get('appId')

        if m.get('appKey') is not None:
            self.app_key = m.get('appKey')

        if m.get('appSecret') is not None:
            self.app_secret = m.get('appSecret')

        if m.get('callbackToken') is not None:
            self.callback_token = m.get('callbackToken')

        if m.get('contactSyncSecret') is not None:
            self.contact_sync_secret = m.get('contactSyncSecret')

        if m.get('corpId') is not None:
            self.corp_id = m.get('corpId')

        if m.get('encodingAesKey') is not None:
            self.encoding_aes_key = m.get('encodingAesKey')

        if m.get('encryptKey') is not None:
            self.encrypt_key = m.get('encryptKey')

        if m.get('proxyUrl') is not None:
            self.proxy_url = m.get('proxyUrl')

        if m.get('verificationToken') is not None:
            self.verification_token = m.get('verificationToken')

        return self

