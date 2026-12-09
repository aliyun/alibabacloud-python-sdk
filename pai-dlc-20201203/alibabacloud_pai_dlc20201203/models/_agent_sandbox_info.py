# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class AgentSandboxInfo(DaraModel):
    def __init__(
        self,
        cpucount: int = None,
        collected_at: str = None,
        disk_total: int = None,
        memory_mb: int = None,
    ):
        # The number of CPU cores. This value is null if not collected.
        self.cpucount = cpucount
        # The collection time in UTC RFC3339 format.
        self.collected_at = collected_at
        # The total disk capacity in bytes. This value is null if not collected.
        self.disk_total = disk_total
        # The memory size in MB. This value is null if not collected.
        self.memory_mb = memory_mb

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpucount is not None:
            result['CPUCount'] = self.cpucount

        if self.collected_at is not None:
            result['CollectedAt'] = self.collected_at

        if self.disk_total is not None:
            result['DiskTotal'] = self.disk_total

        if self.memory_mb is not None:
            result['MemoryMB'] = self.memory_mb

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('CPUCount') is not None:
            self.cpucount = m.get('CPUCount')

        if m.get('CollectedAt') is not None:
            self.collected_at = m.get('CollectedAt')

        if m.get('DiskTotal') is not None:
            self.disk_total = m.get('DiskTotal')

        if m.get('MemoryMB') is not None:
            self.memory_mb = m.get('MemoryMB')

        return self

