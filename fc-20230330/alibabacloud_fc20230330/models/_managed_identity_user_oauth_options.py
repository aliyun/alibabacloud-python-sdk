# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict, Any, List

from darabonba.model import DaraModel

class ManagedIdentityUserOAuthOptions(DaraModel):
    def __init__(
        self,
        custom_parameters: Dict[str, Any] = None,
        scopes: List[str] = None,
    ):
        # Additional non-sensitive parameters passed to the OAuth provider, keyed by parameter name. Supported names and value types are defined by the provider.
        self.custom_parameters = custom_parameters
        # OAuth scopes requested from this provider. Scope names and supported combinations are defined by the provider.
        self.scopes = scopes

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.custom_parameters is not None:
            result['customParameters'] = self.custom_parameters

        if self.scopes is not None:
            result['scopes'] = self.scopes

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('customParameters') is not None:
            self.custom_parameters = m.get('customParameters')

        if m.get('scopes') is not None:
            self.scopes = m.get('scopes')

        return self

