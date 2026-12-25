# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ObserveGroupGoldenMetricInstance(DaraModel):
    def __init__(
        self,
        identity_field: str = None,
        key: str = None,
        region: str = None,
        value: float = None,
    ):
        # 实体标识字段。
        self.identity_field = identity_field
        # 实体键。
        self.key = key
        # 资源地域。
        self.region = region
        # 样本值。
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.identity_field is not None:
            result['identityField'] = self.identity_field

        if self.key is not None:
            result['key'] = self.key

        if self.region is not None:
            result['region'] = self.region

        if self.value is not None:
            result['value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('identityField') is not None:
            self.identity_field = m.get('identityField')

        if m.get('key') is not None:
            self.key = m.get('key')

        if m.get('region') is not None:
            self.region = m.get('region')

        if m.get('value') is not None:
            self.value = m.get('value')

        return self

