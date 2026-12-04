# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RemoveQuotaRoutingRuleRequest(DaraModel):
    def __init__(
        self,
        path_type: str = None,
        quota_path: str = None,
    ):
        # The quota path type. Only nickname is supported. If omitted, the default value is nickname.
        self.path_type = path_type
        # The name path of the sub-quota, which consists of the parent quota name and the sub-quota name connected by a number sign.
        # 
        # This parameter is required.
        self.quota_path = quota_path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.path_type is not None:
            result['pathType'] = self.path_type

        if self.quota_path is not None:
            result['quotaPath'] = self.quota_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('pathType') is not None:
            self.path_type = m.get('pathType')

        if m.get('quotaPath') is not None:
            self.quota_path = m.get('quotaPath')

        return self

