# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_fc20230330 import models as main_models
from darabonba.model import DaraModel

class UpdateSessionManagedIdentityConfig(DaraModel):
    def __init__(
        self,
        oauth: main_models.UpdateSessionManagedIdentityOAuthConfig = None,
    ):
        # The OAuth provider option tables and user identity to update. Omitted tables retain their current values. Empty objects clear them. Non-empty objects replace the corresponding table.
        self.oauth = oauth

    def validate(self):
        if self.oauth:
            self.oauth.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.oauth is not None:
            result['oauth'] = self.oauth.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('oauth') is not None:
            temp_model = main_models.UpdateSessionManagedIdentityOAuthConfig()
            self.oauth = temp_model.from_map(m.get('oauth'))

        return self

