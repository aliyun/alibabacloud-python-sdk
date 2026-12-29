# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateKeywordLibRequest(DaraModel):
    def __init__(
        self,
        distance_enabled: bool = None,
        distance_value: int = None,
        lib_id: str = None,
        lib_name: str = None,
        match_mode: str = None,
        region_id: str = None,
        tenant_code: str = None,
    ):
        # Specifies whether to enable the distance limit for combined words. If this parameter is not specified, the configuration is not modified.
        self.distance_enabled = distance_enabled
        # The distance between combined words, which is the maximum number of characters allowed between keywords in a combined word (&). Valid values: 1 to 20000. This parameter takes effect only when DistanceEnabled is set to true. If this parameter is not specified, the configuration is not modified.
        self.distance_value = distance_value
        # The ID of the keyword library.
        self.lib_id = lib_id
        # The name of the keyword library.
        self.lib_name = lib_name
        # The matching mode of the keyword library. A value of sentence indicates exact match, where a hit occurs only when the text is exactly the same as the keyword. A value of contain indicates inclusion match, where a hit occurs when the text contains the keyword. If this parameter is not specified, the configuration is not modified. The default value is contain.
        self.match_mode = match_mode
        # The region ID.
        self.region_id = region_id
        # The tenant code.
        # 
        # - desensitize: desensitization library.
        self.tenant_code = tenant_code

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.distance_enabled is not None:
            result['DistanceEnabled'] = self.distance_enabled

        if self.distance_value is not None:
            result['DistanceValue'] = self.distance_value

        if self.lib_id is not None:
            result['LibId'] = self.lib_id

        if self.lib_name is not None:
            result['LibName'] = self.lib_name

        if self.match_mode is not None:
            result['MatchMode'] = self.match_mode

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        if self.tenant_code is not None:
            result['TenantCode'] = self.tenant_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DistanceEnabled') is not None:
            self.distance_enabled = m.get('DistanceEnabled')

        if m.get('DistanceValue') is not None:
            self.distance_value = m.get('DistanceValue')

        if m.get('LibId') is not None:
            self.lib_id = m.get('LibId')

        if m.get('LibName') is not None:
            self.lib_name = m.get('LibName')

        if m.get('MatchMode') is not None:
            self.match_mode = m.get('MatchMode')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        if m.get('TenantCode') is not None:
            self.tenant_code = m.get('TenantCode')

        return self

