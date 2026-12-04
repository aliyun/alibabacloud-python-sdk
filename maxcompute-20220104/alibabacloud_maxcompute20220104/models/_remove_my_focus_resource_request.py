# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveMyFocusResourceRequest(DaraModel):
    def __init__(
        self,
        res_name: str = None,
        res_type: str = None,
    ):
        # The name of the project or quota to unwatch.
        # 
        # This parameter is required.
        self.res_name = res_name
        # The type of the resource to unwatch. Use PROJECT for projects.
        # 
        # This parameter is required.
        self.res_type = res_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.res_name is not None:
            result['resName'] = self.res_name

        if self.res_type is not None:
            result['resType'] = self.res_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resName') is not None:
            self.res_name = m.get('resName')

        if m.get('resType') is not None:
            self.res_type = m.get('resType')

        return self

