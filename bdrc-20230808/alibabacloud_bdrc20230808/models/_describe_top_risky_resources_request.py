# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class DescribeTopRiskyResourcesRequest(DaraModel):
    def __init__(
        self,
        resource_category_id: str = None,
        resource_owner_ids: List[int] = None,
        resource_type: str = None,
    ):
        # The resource category ID. Filters the computation results by the specified resource category. If this parameter is not specified, no filtering is applied. You can specify multiple resource category IDs separated by commas (,).
        self.resource_category_id = resource_category_id
        # The list of resource owner IDs, used in cross-account unified management. Filters the computation results by the specified accounts. If this parameter is not specified, data of the current logon account is returned.
        self.resource_owner_ids = resource_owner_ids
        # The resource type.
        self.resource_type = resource_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.resource_category_id is not None:
            result['ResourceCategoryId'] = self.resource_category_id

        if self.resource_owner_ids is not None:
            result['ResourceOwnerIds'] = self.resource_owner_ids

        if self.resource_type is not None:
            result['ResourceType'] = self.resource_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ResourceCategoryId') is not None:
            self.resource_category_id = m.get('ResourceCategoryId')

        if m.get('ResourceOwnerIds') is not None:
            self.resource_owner_ids = m.get('ResourceOwnerIds')

        if m.get('ResourceType') is not None:
            self.resource_type = m.get('ResourceType')

        return self

