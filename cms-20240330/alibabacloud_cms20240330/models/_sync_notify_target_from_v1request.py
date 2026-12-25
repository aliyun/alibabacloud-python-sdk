# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SyncNotifyTargetFromV1Request(DaraModel):
    def __init__(
        self,
        merge_strategy: str = None,
    ):
        # The merge strategy used when synchronizing notification recipients. Valid values:
        # - `MERGE_BY_ID`: Merges by identifier. Webhooks are merged by a combination of identifier and type.
        # - `MERGE_BY_NAME`: Merges by the preceding rules first, and then by name.
        # 
        # Default value: `MERGE_BY_ID`.
        self.merge_strategy = merge_strategy

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.merge_strategy is not None:
            result['mergeStrategy'] = self.merge_strategy

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('mergeStrategy') is not None:
            self.merge_strategy = m.get('mergeStrategy')

        return self

