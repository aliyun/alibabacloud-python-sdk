# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateQuotaRoutingRuleRequest(DaraModel):
    def __init__(
        self,
        body: str = None,
        path_type: str = None,
        quota_path: str = None,
    ):
        # The updated JSON configuration for the routing rule. You can specify a new rule name, routing mode, and matching conditions.
        self.body = body
        # The quota path type. Only nickname is supported. If this parameter is omitted, nickname is used by default.
        self.path_type = path_type
        # The name path of the sub-quota, which consists of the parent quota name and the sub-quota name separated by a number sign.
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
        if self.body is not None:
            result['body'] = self.body

        if self.path_type is not None:
            result['pathType'] = self.path_type

        if self.quota_path is not None:
            result['quotaPath'] = self.quota_path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('body') is not None:
            self.body = m.get('body')

        if m.get('pathType') is not None:
            self.path_type = m.get('pathType')

        if m.get('quotaPath') is not None:
            self.quota_path = m.get('quotaPath')

        return self

