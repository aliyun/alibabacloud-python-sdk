# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class TransformDBInstanceToEcsRequest(DaraModel):
    def __init__(
        self,
        auto_pay: bool = None,
        coupon_no: str = None,
        dbinstance_id: str = None,
        dbinstance_storage_type: str = None,
        effective_time: str = None,
        order_type: str = None,
        storage: int = None,
        target_class: str = None,
    ):
        # Specifies whether to enable automatic payment for the order. Valid values:
        # 
        # - **true**: Enables automatic payment for the order.
        # - **false**: Requires manual payment for the order.
        # 
        # > Default value: **true**.
        # 
        # > The migration order for a pay-as-you-go instance is a zero-amount order and automatic payment is always applied. This parameter does not take effect.
        self.auto_pay = auto_pay
        # Specifies whether to use a coupon. Valid values:
        # - **default**: The default coupon.
        # - **youhuiquan_promotion_option_id_for_blank**: No coupon is used.
        # - Other values: A custom coupon.
        self.coupon_no = coupon_no
        # The ID of the local disk instance to be migrated.
        # 
        # This parameter is required.
        self.dbinstance_id = dbinstance_id
        # The target cloud disk storage type after migration. Valid values: **cloud_essd1** and **cloud_auto**.
        # > If this parameter is not specified, the system automatically selects a value. If instance storage capacity of the original instance is less than 40 GB, the default value is **cloud_essd1**. Otherwise, the default value is **cloud_auto**. If **cloud_auto** is selected, instance storage capacity must be at least 40 GB.
        self.dbinstance_storage_type = dbinstance_storage_type
        # The effective period of the configuration change. Valid values:
        # - **Immediately**: Default value. Takes effect immediately.
        # - **MaintainTime**: Takes effect during the maintenance window of the instance.
        # - **TimePoint**: Takes effect at a specified point in time.
        self.effective_time = effective_time
        # The type of the configuration change. Valid values:
        # 
        # - **UPGRADE**: Upgrades the configuration.
        # - **DOWNGRADE**: Downgrades the configuration.
        # 
        # > Only pay-as-you-go instances are supported.
        # 
        # > Default value: **UPGRADE**. Cross-architecture migration is processed as an upgrade. Set this parameter to UPGRADE.
        self.order_type = order_type
        # Instance storage capacity of the replica set. Unit: GB.
        # > If this parameter is not specified, instance storage capacity of the original instance remains unchanged. The specified value cannot be less than instance storage capacity of the original instance because downgrades are not supported. If the target storage type is **cloud_auto**, instance storage capacity must be at least 40 GB.
        self.storage = storage
        # The target instance type for the cloud disk instance after migration. This parameter is required. The value must be a replica set instance type supported by the cloud disk architecture.
        # 
        # This parameter is required.
        self.target_class = target_class

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_pay is not None:
            result['AutoPay'] = self.auto_pay

        if self.coupon_no is not None:
            result['CouponNo'] = self.coupon_no

        if self.dbinstance_id is not None:
            result['DBInstanceId'] = self.dbinstance_id

        if self.dbinstance_storage_type is not None:
            result['DBInstanceStorageType'] = self.dbinstance_storage_type

        if self.effective_time is not None:
            result['EffectiveTime'] = self.effective_time

        if self.order_type is not None:
            result['OrderType'] = self.order_type

        if self.storage is not None:
            result['Storage'] = self.storage

        if self.target_class is not None:
            result['TargetClass'] = self.target_class

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoPay') is not None:
            self.auto_pay = m.get('AutoPay')

        if m.get('CouponNo') is not None:
            self.coupon_no = m.get('CouponNo')

        if m.get('DBInstanceId') is not None:
            self.dbinstance_id = m.get('DBInstanceId')

        if m.get('DBInstanceStorageType') is not None:
            self.dbinstance_storage_type = m.get('DBInstanceStorageType')

        if m.get('EffectiveTime') is not None:
            self.effective_time = m.get('EffectiveTime')

        if m.get('OrderType') is not None:
            self.order_type = m.get('OrderType')

        if m.get('Storage') is not None:
            self.storage = m.get('Storage')

        if m.get('TargetClass') is not None:
            self.target_class = m.get('TargetClass')

        return self

