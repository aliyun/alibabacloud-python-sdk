# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class CreateIdentityProviderRequest(DaraModel):
    def __init__(
        self,
        body: main_models.CreateIdentityProviderRequestBody = None,
    ):
        # The request body for binding an external identity provider.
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
            temp_model = main_models.CreateIdentityProviderRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class CreateIdentityProviderRequestBody(DaraModel):
    def __init__(
        self,
        identity_provider_type: str = None,
        login_enabled: bool = None,
        metadata: main_models.CreateIdentityProviderRequestBodyMetadata = None,
        sync_enabled: bool = None,
        sync_on_bind: bool = None,
        sync_scope: main_models.CreateIdentityProviderRequestBodySyncScope = None,
    ):
        # The type of the external identity provider. Valid values: DingTalk and Feishu.
        # 
        # This parameter is required.
        self.identity_provider_type = identity_provider_type
        # Specifies whether to allow workspace users to log on through the external identity provider.
        self.login_enabled = login_enabled
        # The application configuration of the external identity provider. When binding DingTalk, you must provide appKey, appSecret, and corpId. When binding Lark, you must provide appId and appSecret.
        self.metadata = metadata
        # Specifies whether to enable organization member synchronization. When enabled, organization members are synchronized as workspace users by the external identity provider.
        self.sync_enabled = sync_enabled
        # Controls the initial synchronization when DingTalk or Lark is bound. If omitted or set to null, the default value is true. If set to false, only the configuration is saved, and synchronization is explicitly triggered later. CustomSSO does not use the vendor pull channel.
        self.sync_on_bind = sync_on_bind
        # Follows the department-based synchronization scope definition. If omitted during creation, the default value is AllAuthorized. The initial vendor synchronization is determined by syncOnBind. If omitted or set to null during an update, the original value is retained. Updating and saving the scope does not automatically trigger a full synchronization.
        self.sync_scope = sync_scope

    def validate(self):
        if self.metadata:
            self.metadata.validate()
        if self.sync_scope:
            self.sync_scope.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_provider_type is not None:
            result['identityProviderType'] = self.identity_provider_type

        if self.login_enabled is not None:
            result['loginEnabled'] = self.login_enabled

        if self.metadata is not None:
            result['metadata'] = self.metadata.to_map()

        if self.sync_enabled is not None:
            result['syncEnabled'] = self.sync_enabled

        if self.sync_on_bind is not None:
            result['syncOnBind'] = self.sync_on_bind

        if self.sync_scope is not None:
            result['syncScope'] = self.sync_scope.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('identityProviderType') is not None:
            self.identity_provider_type = m.get('identityProviderType')

        if m.get('loginEnabled') is not None:
            self.login_enabled = m.get('loginEnabled')

        if m.get('metadata') is not None:
            temp_model = main_models.CreateIdentityProviderRequestBodyMetadata()
            self.metadata = temp_model.from_map(m.get('metadata'))

        if m.get('syncEnabled') is not None:
            self.sync_enabled = m.get('syncEnabled')

        if m.get('syncOnBind') is not None:
            self.sync_on_bind = m.get('syncOnBind')

        if m.get('syncScope') is not None:
            temp_model = main_models.CreateIdentityProviderRequestBodySyncScope()
            self.sync_scope = temp_model.from_map(m.get('syncScope'))

        return self

class CreateIdentityProviderRequestBodySyncScope(DaraModel):
    def __init__(
        self,
        department_ids: List[str] = None,
        mode: str = None,
    ):
        # When the mode is SelectedDepartments, the list must contain at least one non-empty department ID, which should be obtained from ListIdentityProviderDepartments. When the mode is AllAuthorized, pass an empty array or omit this parameter.
        self.department_ids = department_ids
        # AllAuthorized: the full authorized scope, which is limited by the application address book authorization. SelectedDepartments: the selected departments and all their sub-departments. When explicitly submitting syncScope, you must provide a valid mode, which is verified by the backend.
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

class CreateIdentityProviderRequestBodyMetadata(DaraModel):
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
        # The identifier of the custom application used by WeCom. This parameter is required when creating a WeCom binding.
        self.agent_id = agent_id
        # The App ID of the Lark application. This parameter is required when the binding type is Feishu.
        self.app_id = app_id
        # The AppKey of the DingTalk application. This parameter is required when the binding type is DingTalk.
        self.app_key = app_key
        # Required. The secret of the external identity provider application. This parameter is used only for writing and is not returned by query operations.
        self.app_secret = app_secret
        # The signature verification token for the WeCom address book event server. This parameter is required when WeCom incremental synchronization is enabled. This is a sensitive input and is not echoed in the response.
        self.callback_token = callback_token
        # The secret for WeCom address book synchronization. This parameter is required when creating a WeCom binding. This is a sensitive input and is not echoed in the response.
        self.contact_sync_secret = contact_sync_secret
        # The CorpId of the DingTalk enterprise. This parameter is required when the binding type is DingTalk.
        self.corp_id = corp_id
        # The 43-character message encryption key for the WeCom address book event server. This parameter is required when WeCom incremental synchronization is enabled. This is a sensitive input and is not echoed in the response.
        self.encoding_aes_key = encoding_aes_key
        # The data encryption key for event subscription. The value must be consistent with the configuration in the external identity provider application. This parameter is used only for writing and is not returned by query operations.
        self.encrypt_key = encrypt_key
        # The HTTP or HTTPS address of the customer-built proxy used to call the WeCom API. This parameter is required when creating a WeCom binding.
        self.proxy_url = proxy_url
        # The verification token for event subscription. The value must be consistent with the configuration in the external identity provider application. This parameter is used only for writing and is not returned by query operations.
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

