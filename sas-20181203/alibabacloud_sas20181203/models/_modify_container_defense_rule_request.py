# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class ModifyContainerDefenseRuleRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        resource_directory_account_id: int = None,
        rule_action: int = None,
        rule_id: int = None,
        rule_name: str = None,
        rule_switch: int = None,
        rule_type: int = None,
        scope: List[main_models.ModifyContainerDefenseRuleRequestScope] = None,
        whitelist: main_models.ModifyContainerDefenseRuleRequestWhitelist = None,
    ):
        # The description of the rule.
        self.description = description
        self.resource_directory_account_id = resource_directory_account_id
        # The action specified in the rule. Valid values:
        # 
        # - **1**: alert
        # 
        # - **2**: block
        self.rule_action = rule_action
        # The ID of the rule.
        # 
        # > You can call the [ListContainerDefenseRule](https://help.aliyun.com/document_detail/2590599.html) operation to query the IDs of rules.
        self.rule_id = rule_id
        # The name of the rule.
        self.rule_name = rule_name
        # The status of the rule. Valid values:
        # 
        # - **1**: enabled
        # 
        # - **0**: disabled
        self.rule_switch = rule_switch
        # The type of the rule. Valid values:
        # 
        # - 1: system rule
        # 
        # - 2: custom rule
        self.rule_type = rule_type
        # The effective scope of the rule.
        self.scope = scope
        # The whitelist.
        self.whitelist = whitelist

    def validate(self):
        if self.scope:
            for v1 in self.scope:
                 if v1:
                    v1.validate()
        if self.whitelist:
            self.whitelist.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.description is not None:
            result['Description'] = self.description

        if self.resource_directory_account_id is not None:
            result['ResourceDirectoryAccountId'] = self.resource_directory_account_id

        if self.rule_action is not None:
            result['RuleAction'] = self.rule_action

        if self.rule_id is not None:
            result['RuleId'] = self.rule_id

        if self.rule_name is not None:
            result['RuleName'] = self.rule_name

        if self.rule_switch is not None:
            result['RuleSwitch'] = self.rule_switch

        if self.rule_type is not None:
            result['RuleType'] = self.rule_type

        result['Scope'] = []
        if self.scope is not None:
            for k1 in self.scope:
                result['Scope'].append(k1.to_map() if k1 else None)

        if self.whitelist is not None:
            result['Whitelist'] = self.whitelist.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Description') is not None:
            self.description = m.get('Description')

        if m.get('ResourceDirectoryAccountId') is not None:
            self.resource_directory_account_id = m.get('ResourceDirectoryAccountId')

        if m.get('RuleAction') is not None:
            self.rule_action = m.get('RuleAction')

        if m.get('RuleId') is not None:
            self.rule_id = m.get('RuleId')

        if m.get('RuleName') is not None:
            self.rule_name = m.get('RuleName')

        if m.get('RuleSwitch') is not None:
            self.rule_switch = m.get('RuleSwitch')

        if m.get('RuleType') is not None:
            self.rule_type = m.get('RuleType')

        self.scope = []
        if m.get('Scope') is not None:
            for k1 in m.get('Scope'):
                temp_model = main_models.ModifyContainerDefenseRuleRequestScope()
                self.scope.append(temp_model.from_map(k1))

        if m.get('Whitelist') is not None:
            temp_model = main_models.ModifyContainerDefenseRuleRequestWhitelist()
            self.whitelist = temp_model.from_map(m.get('Whitelist'))

        return self

class ModifyContainerDefenseRuleRequestWhitelist(DaraModel):
    def __init__(
        self,
        hash: List[str] = None,
        image: List[str] = None,
        path: List[str] = None,
    ):
        # The hash values of the files that need to be added to the whitelist.
        # 
        # > This parameter is not supported.
        self.hash = hash
        # The images that need to be added to the whitelist.
        self.image = image
        # The paths to the files that need to be added to the whitelist.
        self.path = path

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.hash is not None:
            result['Hash'] = self.hash

        if self.image is not None:
            result['Image'] = self.image

        if self.path is not None:
            result['Path'] = self.path

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('Hash') is not None:
            self.hash = m.get('Hash')

        if m.get('Image') is not None:
            self.image = m.get('Image')

        if m.get('Path') is not None:
            self.path = m.get('Path')

        return self

class ModifyContainerDefenseRuleRequestScope(DaraModel):
    def __init__(
        self,
        all_namespace: int = None,
        cluster_id: str = None,
        namespaces: List[str] = None,
    ):
        # Specifies whether to include all namespaces. Valid values:
        # 
        # - **0**: no
        # 
        # - **1**: yes
        self.all_namespace = all_namespace
        # The ID of the cluster on which the rule takes effect.
        # 
        # > You can call the [DescribeGroupedContainerInstances](~~DescribeGroupedContainerInstances~~) operation to query the IDs of clusters.
        self.cluster_id = cluster_id
        # The namespaces.
        self.namespaces = namespaces

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.all_namespace is not None:
            result['AllNamespace'] = self.all_namespace

        if self.cluster_id is not None:
            result['ClusterId'] = self.cluster_id

        if self.namespaces is not None:
            result['Namespaces'] = self.namespaces

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('AllNamespace') is not None:
            self.all_namespace = m.get('AllNamespace')

        if m.get('ClusterId') is not None:
            self.cluster_id = m.get('ClusterId')

        if m.get('Namespaces') is not None:
            self.namespaces = m.get('Namespaces')

        return self

