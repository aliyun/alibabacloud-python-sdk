# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class UpdateAlertRuleRequest(DaraModel):
    def __init__(
        self,
        annotations: Dict[str, str] = None,
        condition: main_models.AlertRuleCondition = None,
        display_name: str = None,
        interval: int = None,
        labels: Dict[str, str] = None,
        level: str = None,
        message: str = None,
        query: main_models.AlertRuleQuery = None,
        send: main_models.AlertRuleSend = None,
        partition_key: str = None,
    ):
        # The rule annotations.
        self.annotations = annotations
        # The alert condition.
        self.condition = condition
        # The display name of the rule.
        # 
        # This parameter is required.
        self.display_name = display_name
        # The alert check interval, in seconds.
        self.interval = interval
        # The labels.
        self.labels = labels
        # The alert level.
        self.level = level
        # The notification message content of the alert rule.
        self.message = message
        # The query configuration.
        # 
        # This parameter is required.
        self.query = query
        # The alert sending configuration. If you do not specify this parameter, only alert events are generated.
        self.send = send
        # The partition key of the alert rule. When specified, it is used together with `alertRuleId` to locate the rule to be updated. Use the existing partition key of the rule.
        self.partition_key = partition_key

    def validate(self):
        if self.condition:
            self.condition.validate()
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

        if self.display_name is not None:
            result['displayName'] = self.display_name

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

        if self.partition_key is not None:
            result['partitionKey'] = self.partition_key

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('condition') is not None:
            temp_model = main_models.AlertRuleCondition()
            self.condition = temp_model.from_map(m.get('condition'))

        if m.get('displayName') is not None:
            self.display_name = m.get('displayName')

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

        if m.get('partitionKey') is not None:
            self.partition_key = m.get('partitionKey')

        return self

