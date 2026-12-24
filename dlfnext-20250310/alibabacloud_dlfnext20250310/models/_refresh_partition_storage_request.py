# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class RefreshPartitionStorageRequest(DaraModel):
    def __init__(
        self,
        partition_name: str = None,
    ):
        # 要核查的一个分区名，例如 dt=2026-12-01/hour=09。
        # 
        # This parameter is required.
        self.partition_name = partition_name

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.partition_name is not None:
            result['partitionName'] = self.partition_name

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('partitionName') is not None:
            self.partition_name = m.get('partitionName')

        return self

