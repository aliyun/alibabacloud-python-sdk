# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CloneStandardGroupRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        group_name: str = None,
        source_group_id: str = None,
    ):
        # The description of the destination security rule set.
        # 
        # This parameter is required.
        self.description = description
        # The name of the destination security rule set.
        # 
        # This parameter is required.
        self.group_name = group_name
        # The ID of the source security rule set.
        # 
        # This parameter is required.
        self.source_group_id = source_group_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.group_name is not None:
            result['GroupName'] = self.group_name

        if self.source_group_id is not None:
            result['SourceGroupId'] = self.source_group_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('GroupName') is not None:
            self.group_name = m.get('GroupName')

        if m.get('SourceGroupId') is not None:
            self.source_group_id = m.get('SourceGroupId')

        return self

