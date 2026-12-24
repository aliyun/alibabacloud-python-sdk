# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class CreateSessionManagedIdentityConfig(DaraModel):
    def __init__(
        self,
        oauth: main_models.CreateSessionManagedIdentityOAuthConfig = None,
        role: main_models.CreateSessionManagedIdentityRoleConfig = None,
        workload_identity_name: str = None,
    ):
        # OAuth resource credential settings for the managed identity, including M2M and user-delegated OAuth options and the user identity used for user-delegated flows.
        self.oauth = oauth
        # Role settings for temporary credentials. Omitted or null uses the default settings.
        self.role = role
        # The workload identity name used to obtain temporary credentials.
        self.workload_identity_name = workload_identity_name

    def validate(self):
        if self.oauth:
            self.oauth.validate()
        if self.role:
            self.role.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.oauth is not None:
            result['oauth'] = self.oauth.to_map()

        if self.role is not None:
            result['role'] = self.role.to_map()

        if self.workload_identity_name is not None:
            result['workloadIdentityName'] = self.workload_identity_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('oauth') is not None:
            temp_model = main_models.CreateSessionManagedIdentityOAuthConfig()
            self.oauth = temp_model.from_map(m.get('oauth'))

        if m.get('role') is not None:
            temp_model = main_models.CreateSessionManagedIdentityRoleConfig()
            self.role = temp_model.from_map(m.get('role'))

        if m.get('workloadIdentityName') is not None:
            self.workload_identity_name = m.get('workloadIdentityName')

        return self

