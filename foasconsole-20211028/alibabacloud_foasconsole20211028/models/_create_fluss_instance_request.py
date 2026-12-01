# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_foasconsole20211028 import models as main_models
from darabonba.model import DaraModel

class CreateFlussInstanceRequest(DaraModel):
    def __init__(
        self,
        auto_renew: str = None,
        duration: int = None,
        fluss_resource_spec: main_models.FlussResourceSpec = None,
        ha: str = None,
        instance_name: str = None,
        pricing_cycle: str = None,
        promotion_code: str = None,
        region: str = None,
        use_promotion_code: bool = None,
        v_switch_ids: List[str] = None,
        vpc_id: str = None,
    ):
        # Specifies whether to enable auto-renewal for the instance.
        self.auto_renew = auto_renew
        # The subscription duration. The unit is specified by `PricingCycle`.
        # 
        # This parameter is required.
        self.duration = duration
        # The resource specifications of the Fluss instance, including the specifications and quantity of TabletServers, the cloud disk capacity, and the fixed and elastic compute resources for lake-stream integration synchronization.
        # 
        # This parameter is required.
        self.fluss_resource_spec = fluss_resource_spec
        # Specifies whether to enable cross-zone high-availability deployment.
        self.ha = ha
        # The name of the Fluss instance.
        # 
        # This parameter is required.
        self.instance_name = instance_name
        # The unit of the subscription duration. Only `Year` and `Month` are supported.
        # 
        # This parameter is required.
        self.pricing_cycle = pricing_cycle
        # The coupon code used for this subscription.
        self.promotion_code = promotion_code
        # The ID of the region where the Fluss instance is created.
        # 
        # This parameter is required.
        self.region = region
        # Specifies whether to use a coupon for this subscription.
        self.use_promotion_code = use_promotion_code
        # The IDs of the vSwitches used to deploy the Fluss instance. Each vSwitch corresponds to a zone.
        # 
        # This parameter is required.
        self.v_switch_ids = v_switch_ids
        # The ID of the virtual private cloud (VPC) where the Fluss instance is deployed.
        # 
        # This parameter is required.
        self.vpc_id = vpc_id

    def validate(self):
        if self.fluss_resource_spec:
            self.fluss_resource_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.auto_renew is not None:
            result['AutoRenew'] = self.auto_renew

        if self.duration is not None:
            result['Duration'] = self.duration

        if self.fluss_resource_spec is not None:
            result['FlussResourceSpec'] = self.fluss_resource_spec.to_map()

        if self.ha is not None:
            result['Ha'] = self.ha

        if self.instance_name is not None:
            result['InstanceName'] = self.instance_name

        if self.pricing_cycle is not None:
            result['PricingCycle'] = self.pricing_cycle

        if self.promotion_code is not None:
            result['PromotionCode'] = self.promotion_code

        if self.region is not None:
            result['Region'] = self.region

        if self.use_promotion_code is not None:
            result['UsePromotionCode'] = self.use_promotion_code

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.vpc_id is not None:
            result['VpcId'] = self.vpc_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AutoRenew') is not None:
            self.auto_renew = m.get('AutoRenew')

        if m.get('Duration') is not None:
            self.duration = m.get('Duration')

        if m.get('FlussResourceSpec') is not None:
            temp_model = main_models.FlussResourceSpec()
            self.fluss_resource_spec = temp_model.from_map(m.get('FlussResourceSpec'))

        if m.get('Ha') is not None:
            self.ha = m.get('Ha')

        if m.get('InstanceName') is not None:
            self.instance_name = m.get('InstanceName')

        if m.get('PricingCycle') is not None:
            self.pricing_cycle = m.get('PricingCycle')

        if m.get('PromotionCode') is not None:
            self.promotion_code = m.get('PromotionCode')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('UsePromotionCode') is not None:
            self.use_promotion_code = m.get('UsePromotionCode')

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('VpcId') is not None:
            self.vpc_id = m.get('VpcId')

        return self

