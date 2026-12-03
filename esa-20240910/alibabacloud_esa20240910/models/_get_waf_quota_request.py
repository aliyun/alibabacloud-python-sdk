# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class GetWafQuotaRequest(DaraModel):
    def __init__(
        self,
        paths: str = None,
    ):
        # The paths of WAF quotas. Examples:
        # * managed_rules_group: the quota for WAF managed rule groups.
        # * list: the quota for custom lists.
        # * page: the quota for custom response pages.
        # * scene_policy: the quota for scenario-specific protection.
        # 
        # > When you call this operation, Paths is a required parameter. If this parameter is not provided, the API returns InvalidParameter (400), which indicates that the input parameter validation failed.
        self.paths = paths

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.paths is not None:
            result['Paths'] = self.paths

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Paths') is not None:
            self.paths = m.get('Paths')

        return self

