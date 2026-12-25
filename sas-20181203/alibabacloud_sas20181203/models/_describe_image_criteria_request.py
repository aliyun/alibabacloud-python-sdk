# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class DescribeImageCriteriaRequest(DaraModel):
    def __init__(
        self,
        criteria_scene: str = None,
        resource_directory_account_id: int = None,
        value: str = None,
    ):
        # The filter scenario. When set to IMAGE_ASSET, returns the risk level and repository namespace filter options for the image asset list.
        self.criteria_scene = criteria_scene
        self.resource_directory_account_id = resource_directory_account_id
        # The fuzzy match value entered when querying images.
        # 
        # > This parameter supports fuzzy queries for image IDs, image tags, image instance IDs, image repository names, image repository IDs, image repository namespaces, image regions, image digests, and image repository types.
        self.value = value

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.criteria_scene is not None:
            result['CriteriaScene'] = self.criteria_scene

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.value is not None:
            result['Value'] = self.value

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CriteriaScene') is not None:
            self.criteria_scene = m.get('CriteriaScene')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('Value') is not None:
            self.value = m.get('Value')

        return self

