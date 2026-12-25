# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateInterceptionRuleShrinkRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        cluster_name: str = None,
        dst_target_list_shrink: str = None,
        intercept_type: int = None,
        order_index: int = None,
        resource_directory_account_id: int = None,
        rule_name: str = None,
        rule_switch: int = None,
        rule_type: str = None,
        src_target_shrink: str = None,
    ):
        # Specifies the ID of the container cluster to query.
        # > You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to obtain this parameter.
        # 
        # The value of this parameter must be from an ACK cluster. You can call the DescribeClustersV1 operation of Container Service for Kubernetes (CS) to query existing clusters, or call the CreateCluster operation to create a cluster. Then, call the DescribeGroupedContainerInstances operation of Security Center to obtain the ID of a managed cluster.
        # 
        # This parameter is required.
        self.cluster_id = cluster_id
        # The name of the cluster.
        # 
        # This parameter is required.
        self.cluster_name = cluster_name
        # The list of destination objects. The included metric descriptions are as follows:
        # 
        # - targetId: the ID of the destination object. You can invoke the [ListInterceptionTargetPage](~~ListInterceptionTargetPage~~) operation to obtain this parameter.
        # - ports: the list of destination port ranges.
        # 
        # The value of this parameter is a JSON array character string.
        self.dst_target_list_shrink = dst_target_list_shrink
        # The interception mode. Valid values:
        # - **1**: block mode
        # - **2**: alert mode
        # - **3**: allow mode
        # 
        # This parameter is required.
        self.intercept_type = intercept_type
        # The priority of the rule. Valid values: 1 to 1000. A smaller value indicates a higher priority.
        # 
        # This parameter is required.
        self.order_index = order_index
        # The ID of the Resource folder member accounts (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The name of the rule.
        # 
        # This parameter is required.
        self.rule_name = rule_name
        # Specifies whether the rule is enabled. Valid values:
        # - **0**: disabled
        # - **1**: enabled
        # 
        # This parameter is required.
        self.rule_switch = rule_switch
        # The rule type. Valid values:
        # - customize: custom rule
        self.rule_type = rule_type
        # The source object. The included metric descriptions are as follows:
        # 
        # - targetId: the ID of the source object. You can invoke the [ListInterceptionTargetPage](~~ListInterceptionTargetPage~~) operation to obtain this parameter.
        self.src_target_shrink = src_target_shrink

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.cluster_name is not None:
            result['ClusterName'] = self.cluster_name

        if self.dst_target_list_shrink is not None:
            result['DstTargetList'] = self.dst_target_list_shrink

        if self.intercept_type is not None:
            result['InterceptType'] = self.intercept_type

        if self.order_index is not None:
            result['OrderIndex'] = self.order_index

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_switch is not None:
            result['RuleSwitch'] = self.rule_switch

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        if self.src_target_shrink is not None:
            result['SrcTarget'] = self.src_target_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('ClusterName') is not None:
            self.cluster_name = m.get('ClusterName')

        if m.get('DstTargetList') is not None:
            self.dst_target_list_shrink = m.get('DstTargetList')

        if m.get('InterceptType') is not None:
            self.intercept_type = m.get('InterceptType')

        if m.get('OrderIndex') is not None:
            self.order_index = m.get('OrderIndex')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleSwitch') is not None:
            self.rule_switch = m.get('RuleSwitch')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        if m.get('SrcTarget') is not None:
            self.src_target_shrink = m.get('SrcTarget')

        return self

