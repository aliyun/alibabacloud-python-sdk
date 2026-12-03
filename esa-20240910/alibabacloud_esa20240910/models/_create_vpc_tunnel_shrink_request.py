# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateVpcTunnelShrinkRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        name: str = None,
        routes_shrink: str = None,
    ):
        # The description. The description can be up to 512 characters in length.
        self.description = description
        # The name of the VPC tunnel. The name must be 1 to 128 characters in length, start with a letter, and contain only letters, digits, underscores, and hyphens.
        # 
        # This parameter is required.
        self.name = name
        # The list of tunnel routes. You can specify 1 to 20 routes.
        # 
        # This parameter is required.
        self.routes_shrink = routes_shrink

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

        if self.routes_shrink is not None:
            result['Routes'] = self.routes_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('Routes') is not None:
            self.routes_shrink = m.get('Routes')

        return self

