# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyDiskSizeRequest(DaraModel):
    def __init__(
        self,
        auto_pay: bool = None,
        disk_role: str = None,
        fast_mode: bool = None,
        instance_id: str = None,
        node_group_id: str = None,
        promotion_option_no: str = None,
        target: int = None,
        wal_target: int = None,
    ):
        # Specifies whether to automatically pay for all products specified in the Products parameter.
        # - true: Enables automatic payment.
        # - false: Disables automatic payment.
        self.auto_pay = auto_pay
        # The disk role to be adjusted for a dual-disk KV compute group. DATA indicates the data disk, and WAL indicates the write-ahead log (WAL) disk. Omit this parameter for a single-disk compute group.
        self.disk_role = disk_role
        # Specifies whether to restart in fast restart mode. Default value: false.
        # 
        # - true: Restarts the compute nodes in fast restart mode. The compute nodes are restarted in multiple batches. Nodes within a batch are restarted in parallel, and batches are executed sequentially.
        # - false: Restarts the compute nodes in rolling restart mode.
        self.fast_mode = fast_mode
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
        # The target disk size. Unit: GB.
        # 
        # This parameter is required.
        self.target = target
        # The target capacity of a single WAL disk when you expand both the data disk and the WAL disk of a dual-disk KV compute group at the same time. Unit: GiB. In this case, set DiskRole to DATA and specify Target as the target capacity of the data disk. Both target capacities must be greater than the current capacities.
        self.wal_target = wal_target

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_pay is not None:
            result['AutoPay'] = self.auto_pay

        if self.disk_role is not None:
            result['DiskRole'] = self.disk_role

        if self.fast_mode is not None:
            result['FastMode'] = self.fast_mode

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.promotion_option_no is not None:
            result['PromotionOptionNo'] = self.promotion_option_no

        if self.target is not None:
            result['Target'] = self.target

        if self.wal_target is not None:
            result['WalTarget'] = self.wal_target

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoPay') is not None:
            self.auto_pay = m.get('AutoPay')

        if m.get('DiskRole') is not None:
            self.disk_role = m.get('DiskRole')

        if m.get('FastMode') is not None:
            self.fast_mode = m.get('FastMode')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('PromotionOptionNo') is not None:
            self.promotion_option_no = m.get('PromotionOptionNo')

        if m.get('Target') is not None:
            self.target = m.get('Target')

        if m.get('WalTarget') is not None:
            self.wal_target = m.get('WalTarget')

        return self

