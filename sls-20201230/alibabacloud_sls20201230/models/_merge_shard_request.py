# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class MergeShardRequest(DaraModel):
    def __init__(
        self,
        shard_count: int = None,
    ):
        # The number of shards to merge. Valid values: 2 to 16. The merge operation starts from the specified shard and merges the specified number of consecutive adjacent read/write shards. If the preceding conditions are not met, an error is reported.
        self.shard_count = shard_count

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.shard_count is not None:
            result['shardCount'] = self.shard_count

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('shardCount') is not None:
            self.shard_count = m.get('shardCount')

        return self

