# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateProductRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
    ):
        # Briefly describes the purpose of the project.
        self.description = description
        # Sets the name of the project. The name must be 1 to 30 characters in length and can contain Chinese characters, uppercase and lowercase English letters, digits, and underscores (_).
        # 
        # This parameter is required.
        self.name = name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.name is not None:
            result['Name'] = self.name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        return self

