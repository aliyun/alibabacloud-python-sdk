# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class QueryModifyDiskNumberPriceRequest(DaraModel):
    def __init__(
        self,
        disk_role: str = None,
        instance_id: str = None,
        node_group_id: str = None,
        promotion_option_no: str = None,
        target: int = None,
    ):
        # The disk role for which you want to query the price in a dual-disk KV compute group. DATA indicates a data disk, and WAL indicates a write-ahead log (WAL) disk. Omit this parameter for a single-disk compute group.
        self.disk_role = disk_role
        # The instance ID.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The compute group ID.
        # 
        # This parameter is required.
        self.node_group_id = node_group_id
        # The coupon ID.
        self.promotion_option_no = promotion_option_no
        # The target number of nodes.
        # 
        # This parameter is required.
        self.target = target

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.disk_role is not None:
            result['DiskRole'] = self.disk_role

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.promotion_option_no is not None:
            result['PromotionOptionNo'] = self.promotion_option_no

        if self.target is not None:
            result['Target'] = self.target

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('DiskRole') is not None:
            self.disk_role = m.get('DiskRole')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('PromotionOptionNo') is not None:
            self.promotion_option_no = m.get('PromotionOptionNo')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        return self

