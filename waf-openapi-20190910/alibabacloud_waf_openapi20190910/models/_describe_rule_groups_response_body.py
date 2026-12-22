# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_waf_openapi20190910 import models as main_models
from darabonba.model import DaraModel

class DescribeRuleGroupsResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        rule_groups: List[main_models.DescribeRuleGroupsResponseBodyRuleGroups] = None,
        task_status: int = None,
        total: int = None,
        waf_task_id: str = None,
    ):
        # The ID of the request.
        self.request_id = request_id
        # The list of rule groups.
        self.rule_groups = rule_groups
        # The execution status of the current request. Valid values: 
        # - **0**: The task is waiting to be executed.  
        # - **1**: The task is being executed.  
        # - **2**: The task is completed.
        self.task_status = task_status
        # The total number of returned entries.
        self.total = total
        # The ID of the WAF request.
        self.waf_task_id = waf_task_id

    def validate(self):
        if self.rule_groups:
            for v1 in self.rule_groups:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['RequestId'] = self.request_id

        result['RuleGroups'] = []
        if self.rule_groups is not None:
            for k1 in self.rule_groups:
                result['RuleGroups'].append(k1.to_map() if k1 else None)

        if self.task_status is not None:
            result['TaskStatus'] = self.task_status

        if self.total is not None:
            result['Total'] = self.total

        if self.waf_task_id is not None:
            result['WafTaskId'] = self.waf_task_id

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('RequestId') is not None:
            self.request_id = m.get('RequestId')

        self.rule_groups = []
        if m.get('RuleGroups') is not None:
            for k1 in m.get('RuleGroups'):
                temp_model = main_models.DescribeRuleGroupsResponseBodyRuleGroups()
                self.rule_groups.append(temp_model.from_map(k1))

        if m.get('TaskStatus') is not None:
            self.task_status = m.get('TaskStatus')

        if m.get('Total') is not None:
            self.total = m.get('Total')

        if m.get('WafTaskId') is not None:
            self.waf_task_id = m.get('WafTaskId')

        return self

class DescribeRuleGroupsResponseBodyRuleGroups(DaraModel):
    def __init__(
        self,
        desc: str = None,
        domain_list: List[str] = None,
        name: str = None,
        policy_id: int = None,
        rule_cnt: int = None,
        rule_group_template_name: str = None,
        rule_group_update_time: int = None,
        template_policy_id: int = None,
        type: int = None,
        waf_version: int = None,
    ):
        # The description of the rule group.
        self.desc = desc
        # The list of domain names that reference the current rule group.
        self.domain_list = domain_list
        # The name of the rule group.
        self.name = name
        # The ID of the rule group.
        self.policy_id = policy_id
        # The number of rules in the rule group.
        self.rule_cnt = rule_cnt
        # The name of the rule template.
        self.rule_group_template_name = rule_group_template_name
        # The time when the rule group was updated. The value is a UNIX timestamp accurate to seconds.
        self.rule_group_update_time = rule_group_update_time
        # The rule group template.
        self.template_policy_id = template_policy_id
        # The type of the rule group. Valid values:
        # - **10**: system rule group
        # - **1**: custom rule group
        self.type = type
        # The version number of the current configuration. This parameter is used to implement optimistic locking.
        self.waf_version = waf_version

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.desc is not None:
            result['Desc'] = self.desc

        if self.domain_list is not None:
            result['DomainList'] = self.domain_list

        if self.name is not None:
            result['Name'] = self.name

        if self.policy_id is not None:
            result['PolicyId'] = self.policy_id

        if self.rule_cnt is not None:
            result['RuleCnt'] = self.rule_cnt

        if self.rule_group_template_name is not None:
            result['RuleGroupTemplateName'] = self.rule_group_template_name

        if self.rule_group_update_time is not None:
            result['RuleGroupUpdateTime'] = self.rule_group_update_time

        if self.template_policy_id is not None:
            result['TemplatePolicyId'] = self.template_policy_id

        if self.type is not None:
            result['Type'] = self.type

        if self.waf_version is not None:
            result['WafVersion'] = self.waf_version

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Desc') is not None:
            self.desc = m.get('Desc')

        if m.get('DomainList') is not None:
            self.domain_list = m.get('DomainList')

        if m.get('Name') is not None:
            self.name = m.get('Name')

        if m.get('PolicyId') is not None:
            self.policy_id = m.get('PolicyId')

        if m.get('RuleCnt') is not None:
            self.rule_cnt = m.get('RuleCnt')

        if m.get('RuleGroupTemplateName') is not None:
            self.rule_group_template_name = m.get('RuleGroupTemplateName')

        if m.get('RuleGroupUpdateTime') is not None:
            self.rule_group_update_time = m.get('RuleGroupUpdateTime')

        if m.get('TemplatePolicyId') is not None:
            self.template_policy_id = m.get('TemplatePolicyId')

        if m.get('Type') is not None:
            self.type = m.get('Type')

        if m.get('WafVersion') is not None:
            self.waf_version = m.get('WafVersion')

        return self

