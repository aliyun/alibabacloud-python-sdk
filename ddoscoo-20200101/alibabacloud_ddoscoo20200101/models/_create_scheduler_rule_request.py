# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from darabonba.model import DaraModel

class CreateSchedulerRuleRequest(DaraModel):
    def __init__(
        self,
        param: str = None,
        resource_group_id: str = None,
        rule_name: str = None,
        rule_type: int = None,
        rules: str = None,
    ):
        # The details of the CDN interaction rule. The value is a character string in JSON format. The structure is as follows:
        # - **ParamType**: the type of CDN interaction. This parameter is required and must be a character string. Valid values:
        #     - **cdn**: CDN interaction 
        #     - **dcdn**: DCDN interaction
        # - **ParamData**: the parameters for CDN interaction. This parameter is required and must be a map. The structure is as follows:
        #     - **Domain**: the accelerated domain name in CDN. This parameter is required and must be a character string.
        #     - **Cname**: the CNAME of the accelerated domain name. This parameter is required and must be a character string.
        #     - **AccessQps**: the threshold for access QPS. This parameter is required and must be an integer. If the QPS exceeds the threshold, traffic is switched to Anti-DDoS Pro and Anti-DDoS Premium.
        #     - **UpstreamQps**: the threshold for back-to-origin QPS. This parameter is optional and must be an integer. If the QPS is lower than the threshold, traffic is switched to CDN.
        self.param = param
        # The ID of the resource group to which the Anti-DDoS Pro or Anti-DDoS Premium instance belongs in Resource Management. By default, this parameter is empty, which indicates that the instance belongs to the default resource group.
        self.resource_group_id = resource_group_id
        # The name of the rule.
        # 
        # This parameter is required.
        self.rule_name = rule_name
        # The type of the rule. Valid values:
        # - **2**: tiered protection
        # - **3**: cross-border acceleration
        # - **5**: CDN or DCDN interaction
        # - **6**: cloud service interaction
        # - **8**: secure acceleration
        # 
        # This parameter is required.
        self.rule_type = rule_type
        # The details of the general interaction rule. The value is a character string in JSON format. The structure is as follows:
        # - **Type**: the address format of the resource for interaction. This parameter is required and must be a character string. Valid values:
        #     - **A**: IP address
        #     - **CNAME**: domain name
        # - **Value**: the address of the resource for interaction. This parameter is required and must be a character string.
        # - **Priority**: the priority of the rule. This parameter is required and must be an integer. Valid values: **0** to **100**. A larger value indicates a higher priority.
        # - **ValueType**: the type of the resource for interaction. This parameter is required and must be an integer. Valid values:
        #     - **1**: IP address of Anti-DDoS Pro and Anti-DDoS Premium
        #     - **2**: IP addresses of cloud resources (tiered protection)
        #     - **3**: IP address of an acceleration line (cross-border acceleration)
        #     - **5**: accelerated domain name (CDN interaction)
        #     - **6**: IP addresses of cloud resources (cloud service interaction)
        # - **RegionId**: the region ID. This parameter is optional and must be a character string. It is required when **ValueType** is set to **2**.
        # 
        # This parameter is required.
        self.rules = rules

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.param is not None:
            result['Param'] = self.param

        if self.resource_group_id is not None:
            result['ResourceGroupId'] = self.resource_group_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        if self.rules is not None:
            result['Rules'] = self.rules

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Param') is not None:
            self.param = m.get('Param')

        if m.get('ResourceGroupId') is not None:
            self.resource_group_id = m.get('ResourceGroupId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        if m.get('Rules') is not None:
            self.rules = m.get('Rules')

        return self

