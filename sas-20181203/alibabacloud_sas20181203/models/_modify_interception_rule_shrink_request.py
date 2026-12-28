# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class ModifyInterceptionRuleShrinkRequest(DaraModel):
    def __init__(
        self,
        cluster_id: str = None,
        dst_target_shrink: str = None,
        intercept_type: int = None,
        order_index: int = None,
        resource_directory_account_id: int = None,
        rule_id: int = None,
        rule_name: str = None,
        rule_switch: int = None,
        src_target_shrink: str = None,
    ):
        # The ID of the container cluster.
        # > You can call the [DescribeGroupedContainerInstances](https://help.aliyun.com/document_detail/182997.html) operation to retrieve this parameter.
        self.cluster_id = cluster_id
        # The destination object. The metric description is as follows:
        # 
        # - targetId: the ID of the destination object. You can invoke the [ListInterceptionTargetPage](~~ListInterceptionTargetPage~~) operation to retrieve this parameter.
        # - ports: the list of destination port ranges.
        self.dst_target_shrink = dst_target_shrink
        # The Block Mode. Valid values:
        # - **1**: Block Mode
        # - **2**: alert mode
        # - **3**: allow mode
        self.intercept_type = intercept_type
        # The priority of the rule. Valid values: 1 to 1000. A smaller value indicates a higher priority.
        self.order_index = order_index
        # The ID of the member accounts in the resource folder (Alibaba Cloud account).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to retrieve this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The rule ID.
        # 
        # This parameter is required.
        self.rule_id = rule_id
        # The rule name.
        self.rule_name = rule_name
        # The switch status of the rule. Valid values:
        # 
        # - **1**: enabled
        # - **0**: disabled
        self.rule_switch = rule_switch
        # The source rule object. The metric description is as follows:
        # 
        # - targetId: the ID of the source object. You can invoke the [ListInterceptionTargetPage](~~ListInterceptionTargetPage~~) operation to retrieve this parameter.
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

        if self.dst_target_shrink is not None:
            result['DstTarget'] = self.dst_target_shrink

        if self.intercept_type is not None:
            result['InterceptType'] = self.intercept_type

        if self.order_index is not None:
            result['OrderIndex'] = self.order_index

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_switch is not None:
            result['RuleSwitch'] = self.rule_switch

        if self.src_target_shrink is not None:
            result['SrcTarget'] = self.src_target_shrink

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('DstTarget') is not None:
            self.dst_target_shrink = m.get('DstTarget')

        if m.get('InterceptType') is not None:
            self.intercept_type = m.get('InterceptType')

        if m.get('OrderIndex') is not None:
            self.order_index = m.get('OrderIndex')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleSwitch') is not None:
            self.rule_switch = m.get('RuleSwitch')

        if m.get('SrcTarget') is not None:
            self.src_target_shrink = m.get('SrcTarget')

        return self

