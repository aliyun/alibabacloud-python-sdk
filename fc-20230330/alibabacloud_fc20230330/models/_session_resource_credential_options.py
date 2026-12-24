# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class SessionResourceCredentialOptions(DaraModel):
    def __init__(
        self,
        m_2m_options: Dict[str, main_models.ManagedIdentityOAuthOptions] = None,
        user_federation_options: Dict[str, main_models.ManagedIdentityUserOAuthOptions] = None,
    ):
        # Current effective, non-sensitive M2M OAuth options. An empty object means no additional options.
        self.m_2m_options = m_2m_options
        # Current effective, non-sensitive user-delegated OAuth options. An empty object means no additional options. User identity and tokens are never returned.
        self.user_federation_options = user_federation_options

    def validate(self):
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
        result['m2mOptions'] = {}
        if self.m_2m_options is not None:
            for k1, v1 in self.m_2m_options.items():
                result['m2mOptions'][k1] = v1.to_map() if v1 else None

        result['userFederationOptions'] = {}
        if self.user_federation_options is not None:
            for k1, v1 in self.user_federation_options.items():
                result['userFederationOptions'][k1] = v1.to_map() if v1 else None

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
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

        return self

