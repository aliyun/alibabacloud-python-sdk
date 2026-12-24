# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class UpdateSessionManagedIdentityOAuthConfig(DaraModel):
    def __init__(
        self,
        authorization_context: main_models.ManagedIdentityOAuthAuthorizationContext = None,
        m_2m_options: Dict[str, main_models.ManagedIdentityOAuthOptions] = None,
        user_federation_options: Dict[str, main_models.ManagedIdentityUserOAuthOptions] = None,
        user_id: str = None,
        user_token: str = None,
    ):
        # The optional request-only authorization context for user-delegated OAuth with session binding enabled. Omit or pass null when not supplied. An empty object is invalid. It is never inherited, persisted, or returned by read APIs. It does not change identity or provider options. If user authorization is required for affected credentials, the entire update fails without changing the current configuration and returns all required authorization URLs. Complete authorization before retrying.
        self.authorization_context = authorization_context
        # The per-provider M2M (2LO) OAuth options keyed by resource credential provider name. Omission retains the current table. A supplied object replaces the entire table, and an empty object clears it. Providers need not be referenced by the current rules.
        self.m_2m_options = m_2m_options
        # The per-provider user-delegated (USER_FEDERATION / 3LO) OAuth options keyed by resource credential provider name. Omission retains the current table. A supplied object replaces the entire table, and an empty object clears it. Providers need not be referenced by the current rules.
        self.user_federation_options = user_federation_options
        # A non-empty, case-sensitive user ID supplied by the authenticated customer backend. Mutually exclusive with userToken. Replaces the current user identity and clears any previous JWT. Omission retains the current identity. Never returned by Session read APIs.
        self.user_id = user_id
        # The new non-empty user JWT without a Bearer prefix. It is mutually exclusive with userId. It replaces the current user identity and clears any previous userId. Omission retains the current identity. It is never returned by session read APIs. The example shows JWT format only. Use a valid JWT from the configured identity provider.
        self.user_token = user_token

    def validate(self):
        if self.authorization_context:
            self.authorization_context.validate()
        if self.m_2m_options:
            for v1 in self.m_2m_options.values():
                 if v1:
                    v1.validate()
        if self.user_federation_options:
            for v1 in self.user_federation_options.values():
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.authorization_context is not None:
            result['authorizationContext'] = self.authorization_context.to_map()

        result['m2mOptions'] = {}
        if self.m_2m_options is not None:
            for k1, v1 in self.m_2m_options.items():
                result['m2mOptions'][k1] = v1.to_map() if v1 else None

        result['userFederationOptions'] = {}
        if self.user_federation_options is not None:
            for k1, v1 in self.user_federation_options.items():
                result['userFederationOptions'][k1] = v1.to_map() if v1 else None

        if self.user_id is not None:
            result['userId'] = self.user_id

        if self.user_token is not None:
            result['userToken'] = self.user_token

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('authorizationContext') is not None:
            temp_model = main_models.ManagedIdentityOAuthAuthorizationContext()
            self.authorization_context = temp_model.from_map(m.get('authorizationContext'))

        self.m_2m_options = {}
        if m.get('m2mOptions') is not None:
            for k1, v1 in m.get('m2mOptions').items():
                temp_model = main_models.ManagedIdentityOAuthOptions()
                self.m_2m_options[k1] = temp_model.from_map(v1)

        self.user_federation_options = {}
        if m.get('userFederationOptions') is not None:
            for k1, v1 in m.get('userFederationOptions').items():
                temp_model = main_models.ManagedIdentityUserOAuthOptions()
                self.user_federation_options[k1] = temp_model.from_map(v1)

        if m.get('userId') is not None:
            self.user_id = m.get('userId')

        if m.get('userToken') is not None:
            self.user_token = m.get('userToken')

        return self

