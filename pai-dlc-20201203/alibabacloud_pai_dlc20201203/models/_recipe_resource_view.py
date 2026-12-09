# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_pai_dlc20201203 import models as main_models
from darabonba.model import DaraModel

class RecipeResourceView(DaraModel):
    def __init__(
        self,
        resource_id: int = None,
        resource_type: str = None,
        specs: List[main_models.RecipeSpec] = None,
    ):
        # The resource pool row ID.
        self.resource_id = resource_id
        # The resource pool type. Valid values: train and eval.
        self.resource_type = resource_type
        # The list of resource specifications. It uses the CustomJob resource shape (isomorphic to the open_struct_RecipeSpec input parameter) and returns the stored values.
        self.specs = specs

    def validate(self):
        if self.specs:
            for v1 in self.specs:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_id is not None:
            result['ResourceId'] = self.resource_id

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        result['Specs'] = []
        if self.specs is not None:
            for k1 in self.specs:
                result['Specs'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceId') is not None:
            self.resource_id = m.get('ResourceId')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        self.specs = []
        if m.get('Specs') is not None:
            for k1 in m.get('Specs'):
                temp_model = main_models.RecipeSpec()
                self.specs.append(temp_model.from_map(k1))

        return self

