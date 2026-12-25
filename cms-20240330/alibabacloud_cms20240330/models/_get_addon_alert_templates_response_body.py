# -*- coding: utf-8 -*-
# This file is auto-generated, don't edit it. Thanks.
from __future__ import annotations

from typing import List, Dict

from alibabacloud_cms20240330 import models as main_models
from darabonba.model import DaraModel

class GetAddonAlertTemplatesResponseBody(DaraModel):
    def __init__(
        self,
        request_id: str = None,
        rules: List[main_models.GetAddonAlertTemplatesResponseBodyRules] = None,
    ):
        # Id of the request
        self.request_id = request_id
        # The list of add-on alert rule templates. Each element corresponds to an alert rule.
        self.rules = rules

    def validate(self):
        if self.rules:
            for v1 in self.rules:
                 if v1:
                    v1.validate()

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.request_id is not None:
            result['requestId'] = self.request_id

        result['rules'] = []
        if self.rules is not None:
            for k1 in self.rules:
                result['rules'].append(k1.to_map() if k1 else None)

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('requestId') is not None:
            self.request_id = m.get('requestId')

        self.rules = []
        if m.get('rules') is not None:
            for k1 in m.get('rules'):
                temp_model = main_models.GetAddonAlertTemplatesResponseBodyRules()
                self.rules.append(temp_model.from_map(k1))

        return self

class GetAddonAlertTemplatesResponseBodyRules(DaraModel):
    def __init__(
        self,
        annotations: Dict[str, str] = None,
        duration: str = None,
        group: str = None,
        labels: Dict[str, str] = None,
        level: str = None,
        message: str = None,
        name: str = None,
        prom_ql: str = None,
    ):
        # The annotations of the alert rule. Both keys and values are strings, which are used to supplement information such as alert descriptions.
        self.annotations = annotations
        # The duration for which the alert condition must be continuously met.
        self.duration = duration
        # The name of the group to which the alert rule belongs.
        self.group = group
        # The labels of the alert rule. Both keys and values are strings, which can be used to filter rules.
        self.labels = labels
        # The severity level of the alert rule.
        self.level = level
        # The message content in the alert rule template.
        self.message = message
        # The name of the alert rule.
        self.name = name
        # The PromQL expression used to determine whether the alert condition is met.
        self.prom_ql = prom_ql

    def validate(self):
        pass

    def to_map(self):
        result = dict()
        _map = super().to_map()
        if _map is not None:
            result = _map
        if self.annotations is not None:
            result['annotations'] = self.annotations

        if self.duration is not None:
            result['duration'] = self.duration

        if self.group is not None:
            result['group'] = self.group

        if self.labels is not None:
            result['labels'] = self.labels

        if self.level is not None:
            result['level'] = self.level

        if self.message is not None:
            result['message'] = self.message

        if self.name is not None:
            result['name'] = self.name

        if self.prom_ql is not None:
            result['promQL'] = self.prom_ql

        return result

    def from_map(self, m: dict = None):
        m = m or dict()
        if m.get('annotations') is not None:
            self.annotations = m.get('annotations')

        if m.get('duration') is not None:
            self.duration = m.get('duration')

        if m.get('group') is not None:
            self.group = m.get('group')

        if m.get('labels') is not None:
            self.labels = m.get('labels')

        if m.get('level') is not None:
            self.level = m.get('level')

        if m.get('message') is not None:
            self.message = m.get('message')

        if m.get('name') is not None:
            self.name = m.get('name')

        if m.get('promQL') is not None:
            self.prom_ql = m.get('promQL')

        return self

