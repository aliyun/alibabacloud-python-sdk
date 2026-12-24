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
        # 资源提供方，固定为 DLF。
        # 
        # This parameter is required.
        self.provider = provider
        # 可扩展的 Fusion tier 标识，例如 standard、preview。非空且不能全为空白，最多 32 个 Unicode 字符；保存时不校验规格是否已启用。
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

