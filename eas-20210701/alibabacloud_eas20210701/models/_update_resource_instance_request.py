# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class UpdateResourceInstanceRequest(DaraModel):
    def __init__(
        self,
        action: str = None,
        new_disk_performance_level: str = None,
        new_disk_size: str = None,
        reason: str = None,
    ):
        # Updates the scheduling behavior of machine instances in a dedicated resource group. Valid values:
        # - Uncordon: Allows services to be scheduled to this instance.
        # - Cordon: Prevents services from being scheduled to this instance.
        # - Drain: Evicts service instances that are already scheduled to this instance.
        # - ResizeDisk: Expands the system cloud disk.
        # - UpgradeDiskPerformanceLevel: Upgrades the performance level (PL) of the system cloud disk.
        # 
        # This parameter is required.
        self.action = action
        # The performance level (PL) of the system cloud disk after the upgrade. This parameter takes effect only when Action is set to UpgradeDiskPerformanceLevel.
        self.new_disk_performance_level = new_disk_performance_level
        # The size of the system cloud disk after expansion. Unit: GiB. This parameter takes effect only when Action is set to ResizeDisk.
        self.new_disk_size = new_disk_size
        # The reason for the operation. This parameter takes effect only when Action is set to Cordon or Drain.
        self.reason = reason

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.action is not None:
            result['Action'] = self.action

        if self.new_disk_performance_level is not None:
            result['NewDiskPerformanceLevel'] = self.new_disk_performance_level

        if self.new_disk_size is not None:
            result['NewDiskSize'] = self.new_disk_size

        if self.reason is not None:
            result['Reason'] = self.reason

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Action') is not None:
            self.action = m.get('Action')

        if m.get('NewDiskPerformanceLevel') is not None:
            self.new_disk_performance_level = m.get('NewDiskPerformanceLevel')

        if m.get('NewDiskSize') is not None:
            self.new_disk_size = m.get('NewDiskSize')

        if m.get('Reason') is not None:
            self.reason = m.get('Reason')

        return self

