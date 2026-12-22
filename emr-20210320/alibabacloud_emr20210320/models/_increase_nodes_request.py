# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_emr20210320 import models as main_models
from darabonba.model import DaraModel

class IncreaseNodesRequest(DaraModel):
    def __init__(
        self,
        application_configs: List[main_models.ApplicationConfig] = None,
        auto_pay_order: bool = None,
        auto_renew: bool = None,
        cluster_id: str = None,
        increase_node_count: int = None,
        min_increase_node_count: int = None,
        node_group_id: str = None,
        payment_duration: int = None,
        payment_duration_unit: str = None,
        promotions: List[main_models.Promotion] = None,
        region_id: str = None,
    ):
        # The application configurations. The value of N (the number of array elements) ranges from 1 to 1000.
        self.application_configs = application_configs
        # Specifies whether to enable automatic payment for the order involved in this scale-out operation. This parameter takes effect only when the PaymentType parameter of the node group is set to Subscription. Valid values:
        # - true: Enables automatic payment for the order involved in this operation.
        # - false: Disables automatic payment for the order involved in this operation.
        # 
        # Default value: false.
        self.auto_pay_order = auto_pay_order
        # Specifies whether to enable auto-renewal for the nodes added in this scale-out operation. Default value: false. Valid values:
        # - true: Enables auto-renewal.
        # - false: Disables auto-renewal.
        self.auto_renew = auto_renew
        # The cluster ID.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The number of nodes. The number of incremental nodes for this scale-out operation. Valid values: 1 to 500.
        # 
        # This parameter is required.
        self.increase_node_count = increase_node_count
        # The minimum number of nodes accepted for this scale-out operation. Valid values: 1 to 500.
        # 
        # - If this parameter is specified and the ECS inventory is less than the value of IncreaseNodeCount, the scale-out process attempts to create the number of nodes specified by MinIncreaseNodeCount, and the process status is displayed as partially successful PARTIAL_COMPLETED.
        # - If this parameter is not specified and the ECS inventory is less than the value of IncreaseNodeCount, the scale-out process fails and the status is displayed as failed FAILED.
        self.min_increase_node_count = min_increase_node_count
        # The node group ID. The target node group to scale out.
        # 
        # This parameter is required.
        self.node_group_id = node_group_id
        # The payment duration. When the PaymentDurationUnit parameter is set to Month, valid values are 1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 24, 36, 48, and 60.
        self.payment_duration = payment_duration
        # The unit of the payment duration. Valid values:
        # - Month: Month.
        self.payment_duration_unit = payment_duration_unit
        # The list of coupons.
        self.promotions = promotions
        # The region ID.
        # 
        # This parameter is required.
        self.region_id = region_id

    def validate(self):
        if self.application_configs:
            for v1 in self.application_configs:
                 if v1:
                    v1.validate()
        if self.promotions:
            for v1 in self.promotions:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        result['ApplicationConfigs'] = []
        if self.application_configs is not None:
            for k1 in self.application_configs:
                result['ApplicationConfigs'].append(k1.to_map() if k1 else None)

        if self.auto_pay_order is not None:
            result['AutoPayOrder'] = self.auto_pay_order

        if self.auto_renew is not None:
            result['AutoRenew'] = self.auto_renew

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.increase_node_count is not None:
            result['IncreaseNodeCount'] = self.increase_node_count

        if self.min_increase_node_count is not None:
            result['MinIncreaseNodeCount'] = self.min_increase_node_count

        if self.node_group_id is not None:
            result['NodeGroupId'] = self.node_group_id

        if self.payment_duration is not None:
            result['PaymentDuration'] = self.payment_duration

        if self.payment_duration_unit is not None:
            result['PaymentDurationUnit'] = self.payment_duration_unit

        result['Promotions'] = []
        if self.promotions is not None:
            for k1 in self.promotions:
                result['Promotions'].append(k1.to_map() if k1 else None)

        if self.region_id is not None:
            result['RegionId'] = self.region_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        self.application_configs = []
        if m.get('ApplicationConfigs') is not None:
            for k1 in m.get('ApplicationConfigs'):
                temp_model = main_models.ApplicationConfig()
                self.application_configs.append(temp_model.from_map(k1))

        if m.get('AutoPayOrder') is not None:
            self.auto_pay_order = m.get('AutoPayOrder')

        if m.get('AutoRenew') is not None:
            self.auto_renew = m.get('AutoRenew')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('IncreaseNodeCount') is not None:
            self.increase_node_count = m.get('IncreaseNodeCount')

        if m.get('MinIncreaseNodeCount') is not None:
            self.min_increase_node_count = m.get('MinIncreaseNodeCount')

        if m.get('NodeGroupId') is not None:
            self.node_group_id = m.get('NodeGroupId')

        if m.get('PaymentDuration') is not None:
            self.payment_duration = m.get('PaymentDuration')

        if m.get('PaymentDurationUnit') is not None:
            self.payment_duration_unit = m.get('PaymentDurationUnit')

        self.promotions = []
        if m.get('Promotions') is not None:
            for k1 in m.get('Promotions'):
                temp_model = main_models.Promotion()
                self.promotions.append(temp_model.from_map(k1))

        if m.get('RegionId') is not None:
            self.region_id = m.get('RegionId')

        return self

