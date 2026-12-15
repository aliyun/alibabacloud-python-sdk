# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SavedQueryResource(DaraModel):
    def __init__(
        self,
        provider: str = None,
        spec: str = None,
    ):
        # The resource provider. The value is fixed to DLF.
        # 
        # This parameter is required.
        self.provider = provider
        # The extensible Fusion tier identifier, such as standard or preview. The value cannot be empty or consist only of whitespace, and can contain up to 32 Unicode characters. The system does not verify whether the specification is enabled when saving the value.
        # 
        # This parameter is required.
        self.spec = spec

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.provider is not None:
            result['provider'] = self.provider

        if self.spec is not None:
            result['spec'] = self.spec

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('provider') is not None:
            self.provider = m.get('provider')

        if m.get('spec') is not None:
            self.spec = m.get('spec')

        return self

