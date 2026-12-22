# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class Tag(DaraModel):
    def __init__(
        self,
        key: str = None,
        value: str = None,
    ):
        # The label key. This parameter is required and cannot be an empty string. It can be up to 128 characters in length. It cannot start with ```aliyun``` or ```acs:``` and cannot contain ```http://``` or ```https://```
        # 
        # This parameter is required.
        self.key = key
        # The label value. This parameter is optional and can be an empty string. It can be up to 128 characters in length. It cannot start with ```acs:``` and cannot contain ```http://``` or ```https://```
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.key is not None:
            result['Key'] = self.key

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Key') is not None:
            self.key = m.get('Key')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

