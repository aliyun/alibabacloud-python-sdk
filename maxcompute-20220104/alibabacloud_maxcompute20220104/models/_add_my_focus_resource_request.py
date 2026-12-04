# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AddMyFocusResourceRequest(DaraModel):
    def __init__(
        self,
        res_ext: str = None,
        res_name: str = None,
        res_type: str = None,
    ):
        # The optional extended information saved with the focus entry. The console saves the region where the resource is located as a JSON string.
        self.res_ext = res_ext
        # The name of the resource to focus on. Use the project name for projects and the quota name for quotas.
        self.res_name = res_name
        # The type of the resource to focus on. Use PROJECT for projects.
        self.res_type = res_type

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.res_ext is not None:
            result['resExt'] = self.res_ext

        if self.res_name is not None:
            result['resName'] = self.res_name

        if self.res_type is not None:
            result['resType'] = self.res_type

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('resExt') is not None:
            self.res_ext = m.get('resExt')

        if m.get('resName') is not None:
            self.res_name = m.get('resName')

        if m.get('resType') is not None:
            self.res_type = m.get('resType')

        return self

