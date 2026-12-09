# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from alibabacloud_foasconsole20211028 import models as main_models
from darabonba.model import DaraModel

class ModifyFlussInstanceSpecRequest(DaraModel):
    def __init__(
        self,
        fluss_resource_spec: main_models.FlussResourceSpec = None,
        instance_id: str = None,
        promotion_code: str = None,
        region: str = None,
        use_promotion_code: bool = None,
    ):
        # The target resource specifications after the modification. Specify the value based on the `FlussResourceSpec` structure. For example, you can specify the node specifications for TabletServer in the target specifications.
        # 
        # This parameter is required.
        self.fluss_resource_spec = fluss_resource_spec
        # The ID of the Apache Fluss instance whose resource specifications you want to modify.
        # 
        # This parameter is required.
        self.instance_id = instance_id
        # The coupon code used for this specification change.
        self.promotion_code = promotion_code
        # The region ID.
        # 
        # This parameter is required.
        self.region = region
        # Specifies whether to use a coupon for this specification change.
        self.use_promotion_code = use_promotion_code

    def validate(self):
        if self.fluss_resource_spec:
            self.fluss_resource_spec.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.fluss_resource_spec is not None:
            result['FlussResourceSpec'] = self.fluss_resource_spec.to_map()

        if self.instance_id is not None:
            result['InstanceId'] = self.instance_id

        if self.promotion_code is not None:
            result['PromotionCode'] = self.promotion_code

        if self.region is not None:
            result['Region'] = self.region

        if self.use_promotion_code is not None:
            result['UsePromotionCode'] = self.use_promotion_code

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('FlussResourceSpec') is not None:
            temp_model = main_models.FlussResourceSpec()
            self.fluss_resource_spec = temp_model.from_map(m.get('FlussResourceSpec'))

        if m.get('InstanceId') is not None:
            self.instance_id = m.get('InstanceId')

        if m.get('PromotionCode') is not None:
            self.promotion_code = m.get('PromotionCode')

        if m.get('Region') is not None:
            self.region = m.get('Region')

        if m.get('UsePromotionCode') is not None:
            self.use_promotion_code = m.get('UsePromotionCode')

        return self

