# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_emr20210320 import models as main_models
from darabonba.model import DaraModel

class NodeGroupConfig(DaraModel):
    def __init__(
        self,
        additional_security_group_ids: List[str] = None,
        auto_scaling_policy: main_models.AutoScalingPolicy = None,
        compensate_with_on_demand: bool = None,
        component_tags: List[str] = None,
        cost_optimized_config: main_models.CostOptimizedConfig = None,
        data_disks: List[main_models.DataDisk] = None,
        deployment_set_strategy: str = None,
        graceful_shutdown: bool = None,
        instance_types: List[str] = None,
        node_count: int = None,
        node_group_name: str = None,
        node_group_type: str = None,
        node_resize_strategy: str = None,
        payment_type: str = None,
        private_pool_options: main_models.PrivatePoolOptions = None,
        spot_bid_prices: List[main_models.SpotBidPrice] = None,
        spot_instance_remedy: bool = None,
        spot_strategy: str = None,
        subscription_config: main_models.SubscriptionConfig = None,
        system_disk: main_models.SystemDisk = None,
        v_switch_ids: List[str] = None,
        with_public_ip: bool = None,
    ):
        # The additional security groups. These security groups are configured specifically for the node group in addition to the security groups configured for the cluster. Valid values of N: 0 to 2.
        self.additional_security_group_ids = additional_security_group_ids
        # The elastic scaling rules.
        self.auto_scaling_policy = auto_scaling_policy
        # Specifies whether to allow automatic creation of pay-as-you-go instances to meet the demand when nodeResizeStrategy is set to COST_OPTIMIZED and sufficient spot instances cannot be created due to price, inventory, or other reasons.
        self.compensate_with_on_demand = compensate_with_on_demand
        # The custom components.
        self.component_tags = component_tags
        # The cost optimization mode configuration.
        self.cost_optimized_config = cost_optimized_config
        # The data cloud disks. Currently, only one disk type is supported for data cloud disks. Valid values of N: 1.
        self.data_disks = data_disks
        # The deployment set strategy. Valid values:
        # - NONE: does not use a deployment set.
        # - CLUSTER: uses a cluster-level deployment set.
        # - NODE_GROUP: uses a node group-level deployment set.
        # 
        # Default value: NONE.
        self.deployment_set_strategy = deployment_set_strategy
        # Specifies whether to enable graceful shutdown for the components deployed on the node group. Valid values:
        # - true: enables graceful shutdown.
        # - false: disables graceful shutdown.
        # 
        # Default value: false.
        self.graceful_shutdown = graceful_shutdown
        # The node instance types. Valid values of N: 1 to 100.
        self.instance_types = instance_types
        # The number of nodes. Valid values: 1 to 1000.
        self.node_count = node_count
        # The node group name. The name can be up to 128 characters in length and must be unique within the cluster.
        self.node_group_name = node_group_name
        # The node group type. Valid values:
        # - MASTER: management node group.
        # - CORE: storage node group.
        # - TASK: compute node group.
        # 
        # This parameter is required.
        self.node_group_type = node_group_type
        # The node scale-out strategy. Valid values:
        # - COST_OPTIMIZED: cost optimization strategy.
        # - PRIORITY: priority strategy.
        # 
        # Default value: PRIORITY.
        self.node_resize_strategy = node_resize_strategy
        # The billing method of the node group. If you do not specify this parameter, the default value is the same as the billing method of the cluster. Valid values:
        # - PayAsYouGo: pay-as-you-go.
        # - Subscription: subscription.
        # 
        # Default value: PayAsYouGo.
        self.payment_type = payment_type
        # The resource pool strategy used when creating instances. This parameter takes effect only when creating pay-as-you-go instances.
        self.private_pool_options = private_pool_options
        # The bid prices for spot instances. This parameter takes effect only when SpotStrategy is set to SpotWithPriceLimit. Valid values of N: 0 to 100.
        self.spot_bid_prices = spot_bid_prices
        # Specifies whether to enable spot instance replenishment. After this feature is enabled, when a system message indicating that a spot instance will be reclaimed is received, the scaling group attempts to create a new instance to replace the spot instance to be reclaimed. Valid values:
        # - true: enables spot instance replenishment.
        # - false: disables spot instance replenishment.
        # 
        # Default value: false.
        self.spot_instance_remedy = spot_instance_remedy
        # The spot instance strategy. Valid values:
        # - NoSpot: regular pay-as-you-go instance.
        # - SpotWithPriceLimit: spot instance with a maximum bid price.
        # - SpotAsPriceGo: spot instance with an automatic bid price up to the pay-as-you-go price.
        # 
        # Default value: NoSpot.
        self.spot_strategy = spot_strategy
        # The subscription configuration of the node group. If you do not specify this parameter, the default value is the same as the subscription configuration of the cluster.
        self.subscription_config = subscription_config
        # The system cloud disk.
        self.system_disk = system_disk
        # The vSwitch IDs. Valid values of N: 1 to 20.
        self.v_switch_ids = v_switch_ids
        # Specifies whether to assign public IP addresses. Valid values:
        # - true: assigns public IP addresses.
        # - false: does not assign public IP addresses.
        # 
        # Default value: false.
        self.with_public_ip = with_public_ip

    def validate(self):
        if self.auto_scaling_policy:
            self.auto_scaling_policy.validate()
        if self.cost_optimized_config:
            self.cost_optimized_config.validate()
        if self.data_disks:
            for v1 in self.data_disks:
                 if v1:
                    v1.validate()
        if self.private_pool_options:
            self.private_pool_options.validate()
        if self.spot_bid_prices:
            for v1 in self.spot_bid_prices:
                 if v1:
                    v1.validate()
        if self.subscription_config:
            self.subscription_config.validate()
        if self.system_disk:
            self.system_disk.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.additional_security_group_ids is not None:
            result['AdditionalSecurityGroupIds'] = self.additional_security_group_ids

        if self.auto_scaling_policy is not None:
            result['AutoScalingPolicy'] = self.auto_scaling_policy.to_map()

        if self.compensate_with_on_demand is not None:
            result['CompensateWithOnDemand'] = self.compensate_with_on_demand

        if self.component_tags is not None:
            result['ComponentTags'] = self.component_tags

        if self.cost_optimized_config is not None:
            result['CostOptimizedConfig'] = self.cost_optimized_config.to_map()

        result['DataDisks'] = []
        if self.data_disks is not None:
            for k1 in self.data_disks:
                result['DataDisks'].append(k1.to_map() if k1 else None)

        if self.deployment_set_strategy is not None:
            result['DeploymentSetStrategy'] = self.deployment_set_strategy

        if self.graceful_shutdown is not None:
            result['GracefulShutdown'] = self.graceful_shutdown

        if self.instance_types is not None:
            result['InstanceTypes'] = self.instance_types

        if self.node_count is not None:
            result['NodeCount'] = self.node_count

        if self.node_group_name is not None:
            result['NodeGroupName'] = self.node_group_name

        if self.node_group_type is not None:
            result['NodeGroupType'] = self.node_group_type

        if self.node_resize_strategy is not None:
            result['NodeResizeStrategy'] = self.node_resize_strategy

        if self.payment_type is not None:
            result['PaymentType'] = self.payment_type

        if self.private_pool_options is not None:
            result['PrivatePoolOptions'] = self.private_pool_options.to_map()

        result['SpotBidPrices'] = []
        if self.spot_bid_prices is not None:
            for k1 in self.spot_bid_prices:
                result['SpotBidPrices'].append(k1.to_map() if k1 else None)

        if self.spot_instance_remedy is not None:
            result['SpotInstanceRemedy'] = self.spot_instance_remedy

        if self.spot_strategy is not None:
            result['SpotStrategy'] = self.spot_strategy

        if self.subscription_config is not None:
            result['SubscriptionConfig'] = self.subscription_config.to_map()

        if self.system_disk is not None:
            result['SystemDisk'] = self.system_disk.to_map()

        if self.v_switch_ids is not None:
            result['VSwitchIds'] = self.v_switch_ids

        if self.with_public_ip is not None:
            result['WithPublicIp'] = self.with_public_ip

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AdditionalSecurityGroupIds') is not None:
            self.additional_security_group_ids = m.get('AdditionalSecurityGroupIds')

        if m.get('AutoScalingPolicy') is not None:
            temp_model = main_models.AutoScalingPolicy()
            self.auto_scaling_policy = temp_model.from_map(m.get('AutoScalingPolicy'))

        if m.get('CompensateWithOnDemand') is not None:
            self.compensate_with_on_demand = m.get('CompensateWithOnDemand')

        if m.get('ComponentTags') is not None:
            self.component_tags = m.get('ComponentTags')

        if m.get('CostOptimizedConfig') is not None:
            temp_model = main_models.CostOptimizedConfig()
            self.cost_optimized_config = temp_model.from_map(m.get('CostOptimizedConfig'))

        self.data_disks = []
        if m.get('DataDisks') is not None:
            for k1 in m.get('DataDisks'):
                temp_model = main_models.DataDisk()
                self.data_disks.append(temp_model.from_map(k1))

        if m.get('DeploymentSetStrategy') is not None:
            self.deployment_set_strategy = m.get('DeploymentSetStrategy')

        if m.get('GracefulShutdown') is not None:
            self.graceful_shutdown = m.get('GracefulShutdown')

        if m.get('InstanceTypes') is not None:
            self.instance_types = m.get('InstanceTypes')

        if m.get('NodeCount') is not None:
            self.node_count = m.get('NodeCount')

        if m.get('NodeGroupName') is not None:
            self.node_group_name = m.get('NodeGroupName')

        if m.get('NodeGroupType') is not None:
            self.node_group_type = m.get('NodeGroupType')

        if m.get('NodeResizeStrategy') is not None:
            self.node_resize_strategy = m.get('NodeResizeStrategy')

        if m.get('PaymentType') is not None:
            self.payment_type = m.get('PaymentType')

        if m.get('PrivatePoolOptions') is not None:
            temp_model = main_models.PrivatePoolOptions()
            self.private_pool_options = temp_model.from_map(m.get('PrivatePoolOptions'))

        self.spot_bid_prices = []
        if m.get('SpotBidPrices') is not None:
            for k1 in m.get('SpotBidPrices'):
                temp_model = main_models.SpotBidPrice()
                self.spot_bid_prices.append(temp_model.from_map(k1))

        if m.get('SpotInstanceRemedy') is not None:
            self.spot_instance_remedy = m.get('SpotInstanceRemedy')

        if m.get('SpotStrategy') is not None:
            self.spot_strategy = m.get('SpotStrategy')

        if m.get('SubscriptionConfig') is not None:
            temp_model = main_models.SubscriptionConfig()
            self.subscription_config = temp_model.from_map(m.get('SubscriptionConfig'))

        if m.get('SystemDisk') is not None:
            temp_model = main_models.SystemDisk()
            self.system_disk = temp_model.from_map(m.get('SystemDisk'))

        if m.get('VSwitchIds') is not None:
            self.v_switch_ids = m.get('VSwitchIds')

        if m.get('WithPublicIp') is not None:
            self.with_public_ip = m.get('WithPublicIp')

        return self

