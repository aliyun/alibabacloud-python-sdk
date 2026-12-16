# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class PaiDashboardPodResources(DaraModel):
    def __init__(
        self,
        cpu: int = None,
        gpu: int = None,
        memory_gi_b: int = None,
    ):
        # The number of vCPUs for a Dashboard pod.
        self.cpu = cpu
        # The number of GPUs for a Dashboard pod. A value of 0 indicates that no GPU is requested.
        self.gpu = gpu
        # The memory in GiB for a Dashboard pod.
        self.memory_gi_b = memory_gi_b

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cpu is not None:
            result['Cpu'] = self.cpu

        if self.gpu is not None:
            result['Gpu'] = self.gpu

        if self.memory_gi_b is not None:
            result['MemoryGiB'] = self.memory_gi_b

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Cpu') is not None:
            self.cpu = m.get('Cpu')

        if m.get('Gpu') is not None:
            self.gpu = m.get('Gpu')

        if m.get('MemoryGiB') is not None:
            self.memory_gi_b = m.get('MemoryGiB')

        return self

