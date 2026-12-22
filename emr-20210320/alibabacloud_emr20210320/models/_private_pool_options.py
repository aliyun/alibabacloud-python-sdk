# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from darabonba.model import DaraModel

class PrivatePoolOptions(DaraModel):
    def __init__(
        self,
        match_criteria: str = None,
        private_pool_ids: List[str] = None,
    ):
        # The private pool capacity options for instance startup. After an elasticity assurance or capacity reservation takes effect, private pool capacity is generated for you to select when starting instances. Valid values:
        # - Open: open mode. The system automatically matches open private pool capacity. If no eligible private pool capacity is available, public pool resources are used. In this mode, you do not need to specify the PrivatePoolIds parameter.
        # - Target: targeted mode. The instance is started by using the specified private pool capacity. If the specified private pool capacity is unavailable, the instance fails to start. In this mode, you must specify a private pool ID, which means the PrivatePoolIds parameter is required.
        # - None: no private pool mode. The instance is started without using private pool capacity.
        # Default value: None.
        self.match_criteria = match_criteria
        # The list of private pool IDs.
        self.private_pool_ids = private_pool_ids

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.match_criteria is not None:
            result['MatchCriteria'] = self.match_criteria

        if self.private_pool_ids is not None:
            result['PrivatePoolIds'] = self.private_pool_ids

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('MatchCriteria') is not None:
            self.match_criteria = m.get('MatchCriteria')

        if m.get('PrivatePoolIds') is not None:
            self.private_pool_ids = m.get('PrivatePoolIds')

        return self

