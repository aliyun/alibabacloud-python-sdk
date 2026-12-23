# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List

from alibabacloud_sas20181203 import models as main_models
from darabonba.model import DaraModel

class AddContainerDefenseRuleRequest(DaraModel):
    def __init__(
        self,
        description: str = None,
        resource_directory_account_id: int = None,
        rule_action: int = None,
        rule_id: int = None,
        rule_name: str = None,
        rule_switch: int = None,
        rule_type: int = None,
        scope: List[main_models.AddContainerDefenseRuleRequestScope] = None,
        whitelist: main_models.AddContainerDefenseRuleRequestWhitelist = None,
    ):
        # The description of the rule.
        self.description = description
        # The ID of the member accounts in the resource folder (Alibaba Cloud accounts).
        # > You can invoke the [DescribeMonitorAccounts](~~DescribeMonitorAccounts~~) operation to obtain this parameter.
        self.resource_directory_account_id = resource_directory_account_id
        # The action to perform when the rule is matched. Valid values:
        # 
        # - **1**: Alert.
        # 
        # - **2**: Block.
        self.rule_action = rule_action
        # The ID of the rule. You do not need to specify this parameter when creating a rule.
        self.rule_id = rule_id
        # The name of the rule.
        self.rule_name = rule_name
        # Specifies whether to enable the rule. Valid values:
        # 
        # - **0**: Disabled.
        # 
        # - **1**: Enabled.
        self.rule_switch = rule_switch
        # The type of the rule. Valid values:
        # - 2: Custom rule
        # 
        # >Notice: Only the value 2 is supported.
        self.rule_type = rule_type
        # The scope. This parameter is required. You must specify at least one scope entry, such as Scope.1.AllNamespace=1, which indicates that the rule applies to all namespaces. If this parameter is not specified, the API returns a 400 error.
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
                temp_model = main_models.AddContainerDefenseRuleRequestScope()
                self.scope.append(temp_model.from_map(k1))

        if m.get('Whitelist') is not None:
            temp_model = main_models.AddContainerDefenseRuleRequestWhitelist()
            self.whitelist = temp_model.from_map(m.get('Whitelist'))

        return self

class AddContainerDefenseRuleRequestWhitelist(DaraModel):
    def __init__(
        self,
        hash: List[str] = None,
        image: List[str] = None,
        path: List[str] = None,
    ):
        # The file hash.>Notice: This parameter is not supported.
        self.hash = hash
        # The list of images to whitelist.
        self.image = image
        # The list of file paths to whitelist.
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

class AddContainerDefenseRuleRequestScope(DaraModel):
    def __init__(
        self,
        all_namespace: int = None,
        cluster_id: str = None,
        namespaces: List[str] = None,
    ):
        # Specifies whether to include all namespaces. Valid values:
        # 
        # - **0**: Specify the namespaces to include by using the Namespaces parameter.
        # 
        # - **1**: Include all namespaces.
        self.all_namespace = all_namespace
        # The ID of the cluster.
        # > You can call the [DescribeGroupedContainerInstances](https://help.aliyun.com/document_detail/182997.html) operation to query this parameter.
        self.cluster_id = cluster_id
        # The list of namespaces to include.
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

