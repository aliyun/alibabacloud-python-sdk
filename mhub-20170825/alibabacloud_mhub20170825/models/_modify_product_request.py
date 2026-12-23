# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyProductRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        product_id: str = None,
    ):
        # The brief description of the project.
        self.description = description
        # The project name. The name must be 1 to 30 characters in length and can contain Chinese characters, uppercase and lowercase letters, digits, and underscores (_).
        # 
        # This parameter is required.
        self.name = name
        # The project ID.
        # 
        # This parameter is required.
        self.product_id = product_id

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

        if self.product_id is not None:
            result['ProductId'] = self.product_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('ProductId') is not None:
            self.product_id = m.get('ProductId')

        return self

