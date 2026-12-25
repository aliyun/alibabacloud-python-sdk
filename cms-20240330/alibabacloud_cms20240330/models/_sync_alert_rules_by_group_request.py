# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class SyncAlertRulesByGroupRequest(DaraModel):
    def __init__(
        self,
        biz_source: str = None,
        datasource: main_models.AlertRuleDataSource = None,
        group: str = None,
        rules: List[main_models.SyncAlertRulesByGroupRequestRules] = None,
        workspace: str = None,
    ):
        # The business source (monitoring type), which serves as the identifier for the business source of the rule. This value is consistent with the app code in CloudMonitor 2.0. If you do not specify this parameter, the system attempts to obtain the value from labels._cms_app_name.
        self.biz_source = biz_source
        # The shared datasource config for the rules. Rules in the list often share the same data source. In this case, you can specify the datasource config in the top-level datasource field instead of specifying it in individual rules. This parameter is of the object type. For more information about each field, see the descriptions of the datasource.* fields.
        self.datasource = datasource
        # The group to which the rules belong. A group is the minimum unit for batch rule synchronization. Within the same group under the same user ID, the display name of an alert rule must be unique. The API uses the combination of the user ID, group, and rule display name to determine whether each rule provided in the rules parameter should be created, updated, or deleted.
        # 
        # This parameter is required.
        self.group = group
        # The list of alert rule objects for the batch synchronization operation. These alert rules must belong to the same group. The API compares all existing rules in the group with the rules provided in the list to ensure that the rule configurations in the group under the user ID are synchronized with the provided rules after the API call:
        # - Create: If a rule exists in the provided list but not in the database, the rule is created.
        # - Update: If a rule exists in both the provided list and the database, the rule is updated.
        # - Delete: If a rule does not exist in the provided list but exists in the database, the rule is deleted.
        # The preceding operations use the combination of the user ID, group, and rule display name as the unique identifier of the rule.
        # The rules parameter is a list of objects. For more information about the detailed attributes of the rule objects, see the descriptions of the rule.* fields.
        # A single group can contain up to 50 rules.
        self.rules = rules
        # The ID of the workspace to which the rules belong. If you do not specify this parameter, the default workspace is used. The default workspace is named in the format of default-cms-userId-regionId.
        self.workspace = workspace

    def validate(self):
        if self.datasource:
            self.datasource.validate()
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.biz_source is not None:
            result['bizSource'] = self.biz_source

        if self.datasource is not None:
            result['datasource'] = self.datasource.to_map()

        if self.group is not None:
            result['group'] = self.group

        result['rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['rules'].append(k1.to_map() if k1 else None)

        if self.workspace is not None:
            result['workspace'] = self.workspace

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('bizSource') is not None:
            self.biz_source = m.get('bizSource')

        if m.get('datasource') is not None:
            temp_model = main_models.AlertRuleDataSource()
            self.datasource = temp_model.from_map(m.get('datasource'))

        if m.get('group') is not None:
            self.group = m.get('group')

        self.rules = []
        if m.get('rules') is not None:
            for k1 in m.get('rules'):
                temp_model = main_models.SyncAlertRulesByGroupRequestRules()
                self.rules.append(temp_model.from_map(k1))

        if m.get('workspace') is not None:
            self.workspace = m.get('workspace')

        return self

class SyncAlertRulesByGroupRequestRules(DaraModel):
    def __init__(
        self,
        annotations: Dict[str, str] = None,
        condition: main_models.AlertRuleCondition = None,
        datasource: main_models.AlertRuleDataSource = None,
        display_name: str = None,
        enabled: bool = None,
        interval: int = None,
        labels: Dict[str, str] = None,
        level: str = None,
        message: str = None,
        query: main_models.AlertRuleQuery = None,
        send: main_models.AlertRuleSend = None,
    ):
        # The annotations of the rule. The key is the annotation key, and the value is the annotation value.
        self.annotations = annotations
        # The alert trigger condition for the rule.
        self.condition = condition
        # The datasource config for the rule. If no specific data source is configured for the rule, the shared data source provided in the request body is used.
        self.datasource = datasource
        # The display name of the alert rule. This name is used to match existing rules in the same group during synchronization.
        # 
        # This parameter is required.
        self.display_name = display_name
        # Specifies whether to enable the alert rule. A value of `true` indicates that the rule is enabled. A value of `false` indicates that the rule is disabled.
        self.enabled = enabled
        # The alert check interval. Unit: seconds.
        self.interval = interval
        # The labels of the rule. The key is the label key, and the value is the label value. You can use labels to filter the rule list when you query rules.
        self.labels = labels
        # The severity level of the alert. Common values include `CRITICAL`, `ERROR`, `WARNING`, and `INFO`.
        self.level = level
        # The alert message that is sent when the alert rule is triggered.
        self.message = message
        # The query configuration for the rule. This configuration is used to obtain the data required to determine whether to trigger the alert.
        # 
        # This parameter is required.
        self.query = query
        # The alert notification configuration for the rule.
        self.send = send

    def validate(self):
        if self.condition:
            self.condition.validate()
        if self.datasource:
            self.datasource.validate()
        if self.query:
            self.query.validate()
        if self.send:
            self.send.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.annotations is not None:
            result['annotations'] = self.annotations

        if self.condition is not None:
            result['condition'] = self.condition.to_map()

        if self.datasource is not None:
            result['datasource'] = self.datasource.to_map()

        if self.display_name is not None:
            result['displayName'] = self.display_name

        if self.enabled is not None:
            result['enabled'] = self.enabled

        if self.interval is not None:
            result['interval'] = self.interval

        if self.labels is not None:
            result['labels'] = self.labels

        if self.level is not None:
            result['level'] = self.level

        if self.message is not None:
            result['message'] = self.message

        if self.query is not None:
            result['query'] = self.query.to_map()

        if self.send is not None:
            result['send'] = self.send.to_map()

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('condition') is not None:
            temp_model = main_models.AlertRuleCondition()
            self.condition = temp_model.from_map(m.get('condition'))

        if m.get('datasource') is not None:
            temp_model = main_models.AlertRuleDataSource()
            self.datasource = temp_model.from_map(m.get('datasource'))

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

        if m.get('enabled') is not None:
            self.enabled = m.get('enabled')

        if m.get('interval') is not None:
            self.interval = m.get('interval')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('level') is not None:
            self.level = m.get('level')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('query') is not None:
            temp_model = main_models.AlertRuleQuery()
            self.query = temp_model.from_map(m.get('query'))

        if m.get('send') is not None:
            temp_model = main_models.AlertRuleSend()
            self.send = temp_model.from_map(m.get('send'))

        return self

