# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateLicenseKeyRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        key_name: str = None,
    ):
        # The purpose description of the collection credential. The description can be up to 256 characters in length. The server removes leading and trailing whitespace. A blank description is treated as not provided.
        self.description = description
        # The name of the collection credential. The name is case-sensitive and must be 1 to 32 characters in length. It can contain only letters, digits, underscores (_), and hyphens (-). Only system_initial indicates the initial system credential. initial and default can be used as regular names.
        # 
        # This parameter is required.
        self.key_name = key_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['description'] = self.description

        if self.key_name is not None:
            result['keyName'] = self.key_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('description') is not None:
            self.description = m.get('description')

        if m.get('keyName') is not None:
            self.key_name = m.get('keyName')

        return self

