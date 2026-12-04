# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyRCInstanceRequest(DaraModel):
    def __init__(
        self,
        auto_pay: bool = None,
        auto_use_coupon: bool = None,
        business_info: str = None,
        direction: str = None,
        dry_run: bool = None,
        instance_id: str = None,
        instance_type: str = None,
        promotion_code: str = None,
        reboot_time: str = None,
        reboot_when_finished: bool = None,
        region_id: str = None,
    ):
        # Specifies whether to enable automatic payment. Valid values:
        # - **true** (default): enables automatic payment. Make sure that your account balance is sufficient.
        # - **false**: generates an order without deducting fees.
        # > If the balance of your payment method is insufficient, you can set the AutoPay parameter to false. An unpaid order is generated, and you can log on to the ApsaraDB RDS console to pay for the order.
        # >
        self.auto_pay = auto_pay
        # Specifies whether to automatically use coupons. Valid values:
        # - **true**: yes. This is the default value.
        # - **false**: no.
        # 
        # > If you use a coupon and then downgrade the instance type, the amount deducted by the voucher is not refunded.
        self.auto_use_coupon = auto_use_coupon
        # The extended business information. Pass the information as a JSON-formatted string.
        self.business_info = business_info
        # The upgrade or downgrade direction of the instance. Valid values:
        # > You do not need to specify this parameter. The system automatically determines whether to upgrade or downgrade the instance. If you want to specify this parameter, follow these rules:
        # - **Up** (default): upgrades the instance type. Make sure that the balance of your payment method is sufficient.
        # - **Down**: downgrades the instance type. When the instance type specified by InstanceType is lower than the current instance type, set Direction to Down.
        self.direction = direction
        # Specifies whether to perform a precheck on this operation. Valid values:
        # - **true**: performs a precheck without modifying the instance. The system checks items such as request parameters, request format, service limits, and inventory.
        # - **false**: sends a normal request and modifies the instance directly after the request passes the precheck. This is the default value.
        self.dry_run = dry_run
        # The instance ID.
        self.instance_id = instance_id
        # The destination instance type. For more information about the resource specifications supported by ApsaraDB RDS Target instances, see [ApsaraDB RDS Target instance types](https://help.aliyun.com/document_detail/2844823.html).
        self.instance_type = instance_type
        # The coupon code.
        self.promotion_code = promotion_code
        # The restart time of the instance.
        # 
        # - If RebootWhenFinished is set to **false** and the instance is in the **Running** state, you **must** specify a restart time within 48 hours.
        # - Specify the time in the ISO 8601 standard in the `yyyy-MM-ddTHH:mmZ` format. The time must be in UTC.
        self.reboot_time = reboot_time
        # Specifies whether to immediately restart the instance after the instance type change is complete. Valid values:
        # 
        # - **true**: yes. This is the default value.
        # - **false**: no.
        # 
        # > If the instance is in the **Stopped** state, it remains in the original state and is not restarted even if you set RebootWhenFinished=true.
        self.reboot_when_finished = reboot_when_finished
        # The region ID of the instance.
        self.region_id = region_id

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_pay is not None:
            result['AutoPay'] = self.auto_pay

        if self.auto_use_coupon is not None:
            result['AutoUseCoupon'] = self.auto_use_coupon

        if self.business_info is not None:
            result['BusinessInfo'] = self.business_info

        if self.direction is not None:
            result['Direction'] = self.direction

        if self.dry_run is not None:
            result['DryRun'] = self.dry_run

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.instance_type is not None:
            result['InstanceType'] = self.instance_type

        if self.promotion_code is not None:
            result['PromotionCode'] = self.promotion_code

        if self.reboot_time is not None:
            result['RebootTime'] = self.reboot_time

        if self.reboot_when_finished is not None:
            result['RebootWhenFinished'] = self.reboot_when_finished

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoPay') is not None:
            self.auto_pay = m.get('AutoPay')

        if m.get('AutoUseCoupon') is not None:
            self.auto_use_coupon = m.get('AutoUseCoupon')

        if m.get('BusinessInfo') is not None:
            self.business_info = m.get('BusinessInfo')

        if m.get('Direction') is not None:
            self.direction = m.get('Direction')

        if m.get('DryRun') is not None:
            self.dry_run = m.get('DryRun')

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('InstanceType') is not None:
            self.instance_type = m.get('InstanceType')

        if m.get('PromotionCode') is not None:
            self.promotion_code = m.get('PromotionCode')

        if m.get('RebootTime') is not None:
            self.reboot_time = m.get('RebootTime')

        if m.get('RebootWhenFinished') is not None:
            self.reboot_when_finished = m.get('RebootWhenFinished')

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

