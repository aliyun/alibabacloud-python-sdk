# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ScalingAnalyzeResult(DaraModel):
    def __init__(
        self,
        actual_usage: float = None,
        ideal_usage: float = None,
        release_cores: int = None,
        reserved_cores: int = None,
    ):
        # The actual resource utilization.
        self.actual_usage = actual_usage
        # The ideal resource usage.
        self.ideal_usage = ideal_usage
        # The number of released cores for fixed resources (non-master).
        self.release_cores = release_cores
        # The number of reserved cores for fixed resources (non-master).
        self.reserved_cores = reserved_cores

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.actual_usage is not None:
            result['ActualUsage'] = self.actual_usage

        if self.ideal_usage is not None:
            result['IdealUsage'] = self.ideal_usage

        if self.release_cores is not None:
            result['ReleaseCores'] = self.release_cores

        if self.reserved_cores is not None:
            result['ReservedCores'] = self.reserved_cores

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ActualUsage') is not None:
            self.actual_usage = m.get('ActualUsage')

        if m.get('IdealUsage') is not None:
            self.ideal_usage = m.get('IdealUsage')

        if m.get('ReleaseCores') is not None:
            self.release_cores = m.get('ReleaseCores')

        if m.get('ReservedCores') is not None:
            self.reserved_cores = m.get('ReservedCores')

        return self

