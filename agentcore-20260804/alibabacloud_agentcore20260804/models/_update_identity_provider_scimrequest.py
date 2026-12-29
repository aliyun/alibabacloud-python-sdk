# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_agentcore20260804 import models as main_models
from darabonba.model import DaraModel

class UpdateIdentityProviderSCIMRequest(DaraModel):
    def __init__(
        self,
        body: main_models.UpdateIdentityProviderSCIMRequestBody = None,
    ):
        # Submit business parameters as described in this operation. The body parameters of public APIs are mapped to backend wrappers by the gateway. Do not mix them with direct backend body wrappers.
        # 
        # This parameter is required.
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
            temp_model = main_models.UpdateIdentityProviderSCIMRequestBody()
            self.body = temp_model.from_map(m.get('body'))

        return self

class UpdateIdentityProviderSCIMRequestBody(DaraModel):
    def __init__(
        self,
        clear_source: str = None,
        confirmation: str = None,
        sync_enabled: bool = None,
    ):
        # When switching methods, set this parameter to JIT or SCIM based on the conflict prompt. You must also pass syncEnabled=false and confirmation. Omit this parameter for normal disabling to retain existing users.
        self.clear_source = clear_source
        # Pass the summary from the conflict prompt only after confirming deletion. If the user set changes, you must confirm again. Submit the target configuration only after the cleanup task succeeds.
        self.confirmation = confirmation
        # Do not set this parameter to true during CustomSSO initialization. You can only update this parameter later by calling UpdateIdentityProviderSCIM. Determine the result based on operationStatus.
        # 
        # This parameter is required.
        self.sync_enabled = sync_enabled

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.clear_source is not None:
            result['clearSource'] = self.clear_source

        if self.confirmation is not None:
            result['confirmation'] = self.confirmation

        if self.sync_enabled is not None:
            result['syncEnabled'] = self.sync_enabled

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('clearSource') is not None:
            self.clear_source = m.get('clearSource')

        if m.get('confirmation') is not None:
            self.confirmation = m.get('confirmation')

        if m.get('syncEnabled') is not None:
            self.sync_enabled = m.get('syncEnabled')

        return self

