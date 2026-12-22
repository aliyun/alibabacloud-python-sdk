# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class SystemDisk(DaraModel):
    def __init__(
        self,
        category: str = None,
        count: int = None,
        performance_level: str = None,
        size: int = None,
    ):
        # The disk category. Valid values:
        # - cloud_efficiency: Ultra disk.
        # - cloud_ssd: Standard SSD.
        # - cloud_essd: ESSD.
        # - cloud: Basic disk.
        # 
        # This parameter is required.
        self.category = category
        # The number of system cloud disks per node. Default value: 1.
        self.count = count
        # The settings for the performance level (PL) when an ESSD is used as the system cloud disk. Valid values:
        # - PL0: A single disk delivers up to 10,000 random read/write IOPS.
        # - PL1 (default): A single disk delivers up to 50,000 random read/write IOPS.
        # - PL2: A single disk delivers up to 100,000 random read/write IOPS.
        # - PL3: A single disk delivers up to 1,000,000 random read/write IOPS.
        # 
        # Default value: PL1.
        self.performance_level = performance_level
        # The size of the disk. Unit: GB.
        # 
        # This parameter is required.
        self.size = size

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.category is not None:
            result['Category'] = self.category

        if self.count is not None:
            result['Count'] = self.count

        if self.performance_level is not None:
            result['PerformanceLevel'] = self.performance_level

        if self.size is not None:
            result['Size'] = self.size

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Category') is not None:
            self.category = m.get('Category')

        if m.get('Count') is not None:
            self.count = m.get('Count')

        if m.get('PerformanceLevel') is not None:
            self.performance_level = m.get('PerformanceLevel')

        if m.get('Size') is not None:
            self.size = m.get('Size')

        return self

