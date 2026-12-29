# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDiskPoolAttributeRequest(DaraModel):
    def __init__(
        self,
        client_token: str = None,
        disk_pool_id: str = None,
        disk_pool_name: str = None,
        enable_auto_expand: bool = None,
        expand_target_threshold: float = None,
        expand_trigger_free_threshold: float = None,
        region_id: str = None,
    ):
        # The client token that uniquely identifies the request.
        self.client_token = client_token
        # The ID of the disk pool.
        # 
        # This parameter is required.
        self.disk_pool_id = disk_pool_id
        # The name of the disk pool.
        self.disk_pool_name = disk_pool_name
        # Specifies whether to enable automatic capacity expansion.
        self.enable_auto_expand = enable_auto_expand
        # The expansion step for automatic capacity expansion. The expanded capacity equals the total capacity of the disk pool multiplied by the expansion step. Valid values: 0.1 to 1, which indicates 10% to 100%.
        self.expand_target_threshold = expand_target_threshold
        # The percentage of remaining capacity in the disk pool that triggers automatic expansion. When the remaining capacity percentage is less than or equal to this threshold, automatic expansion is triggered. Valid values: 0.1 to 0.5, which indicates 10% to 50%.
        self.expand_trigger_free_threshold = expand_trigger_free_threshold
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.client_token is not None:
            result['ClientToken'] = self.client_token

        if self.disk_pool_id is not None:
            result['DiskPoolId'] = self.disk_pool_id

        if self.disk_pool_name is not None:
            result['DiskPoolName'] = self.disk_pool_name

        if self.enable_auto_expand is not None:
            result['EnableAutoExpand'] = self.enable_auto_expand

        if self.expand_target_threshold is not None:
            result['ExpandTargetThreshold'] = self.expand_target_threshold

        if self.expand_trigger_free_threshold is not None:
            result['ExpandTriggerFreeThreshold'] = self.expand_trigger_free_threshold

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClientToken') is not None:
            self.client_token = m.get('ClientToken')

        if m.get('DiskPoolId') is not None:
            self.disk_pool_id = m.get('DiskPoolId')

        if m.get('DiskPoolName') is not None:
            self.disk_pool_name = m.get('DiskPoolName')

        if m.get('EnableAutoExpand') is not None:
            self.enable_auto_expand = m.get('EnableAutoExpand')

        if m.get('ExpandTargetThreshold') is not None:
            self.expand_target_threshold = m.get('ExpandTargetThreshold')

        if m.get('ExpandTriggerFreeThreshold') is not None:
            self.expand_trigger_free_threshold = m.get('ExpandTriggerFreeThreshold')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

